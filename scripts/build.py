#!/usr/bin/env python3
"""Validasi lalu rakit satu halaman per surah, Markdown (Notion), dan indeks portal.
Sumber: K5 (tema/subtema), data/pecahan/ (pecahan hafalan), data/tadabbur/NNN/ (materi per unit),
data/bagian.json (surah yang dipecah per part: {"2": [ayat akhir part 1, part 2]}).
Pakai: python3 scripts/build.py
       python3 scripts/build.py --pratinjau <surah> <awal> <akhir>
         (tinjau hasil P2: hanya materi rentang itu, ke pratinjau/pratinjau.html; docs/ tidak disentuh)
"""
import html, json, re, sys
from datetime import datetime, timedelta, timezone
from common import ROOT, load, jumlah_ayat, kata_ayat, terjemah, angka_arab, slug
import peta_depag

BATAS_HALAMAN = 1_000_000  # byte; di atas ini sarankan dipecah per part
errors = []
belum = []  # kata yang belum masuk mufradat (peringatan, bukan galat)
def cek(ok, msg):
    if not ok:
        errors.append(msg)
    return ok

def sambung(blok, awal, akhir, label):
    n = awal
    for b in blok:
        if not cek(b["dari"] is not None and b["sampai"] is not None, f"{label}: rentang belum lengkap di K5"):
            return
        cek(b["dari"] == n, f"{label}: mulai ayat {b['dari']}, seharusnya {n}")
        n = b["sampai"] + 1
    cek(n == akhir + 1, f"{label}: berakhir di ayat {n-1}, seharusnya {akhir}")

def susun(s, items, pecahan):
    """Pohon tema -> subtema -> unit (unit = satu berkas materi)."""
    tema = []
    for x in (i for i in items if i["s"] == s):
        node = dict(id=x["id"], judul=x["judul"], dari=x["dari"], sampai=x["sampai"], pecahan=not x["hlm"])
        if x["sub"]:
            tema[-1]["sub"].append(node)
        else:
            tema.append(dict(node, sub=[]))
    cek(bool(tema), f"surah {s}: belum ada tema di K5")
    sambung(tema, 1, jumlah_ayat(s), f"surah {s} tema")
    sisa = dict(pecahan)
    for t in tema:
        if not t["sub"]:
            t["sub"] = [{k: t[k] for k in ("id", "judul", "dari", "sampai", "pecahan")}]
        sambung(t["sub"], t["dari"], t["sampai"], f"{t['id']} subtema")
        for u in t["sub"]:
            bagi = sisa.pop(u["id"], None)
            if bagi:
                u["unit"] = [dict(dari=d, sampai=k, judul=j, pecahan=True) for d, k, j in bagi]
                sambung(u["unit"], u["dari"], u["sampai"], f"{u['id']} pecahan")
            else:
                u["unit"] = [{k: u[k] for k in ("dari", "sampai", "judul", "pecahan")}]
    cek(not sisa, f"surah {s}: ID pecahan tidak ada di K5: {', '.join(sisa)}")
    return tema

def potong(w, r):
    return " ".join(w[r[0] - 1 : r[0] - 1 + r[1]])

def cek_materi(d, s, unit, nama):
    if not cek(d.get("surah") == s and (d.get("dari"), d.get("sampai")) == (unit["dari"], unit["sampai"]),
               f"{nama}: surah/rentang di dalam berkas tidak cocok dengan nama berkas"):
        return
    cek(bool(d.get("inti_tema")), f"{nama}: 'inti_tema' kosong")
    if not cek([a["no"] for a in d["ayat"]] == list(range(d["dari"], d["sampai"] + 1)),
               f"{nama}: daftar ayat tidak lengkap/tidak urut"):
        return
    for a in d["ayat"]:
        n = len(kata_ayat(s, a["no"]))
        tag = f"{nama} ayat {a['no']}"
        cek(sum(j for j, _ in a["per_kata"]) == n, f"{tag}: per_kata mencakup {sum(j for j,_ in a['per_kata'])} dari {n} kata")
        cek(all(j > 0 and arti.strip() for j, arti in a["per_kata"]), f"{tag}: per_kata kosong")
        for r in [a["cue_arab"]] + [m["kata"] for m in a["mufradat"]]:
            cek(r[0] >= 1 and r[1] >= 1 and r[0] + r[1] - 1 <= n, f"{tag}: indeks kata {r} di luar ayat")
        for k in ("cue_makna", "tadabbur", "mendalam", "mufradat"):
            cek(bool(a.get(k)), f"{tag}: '{k}' kosong")
        ada = {i for m in a["mufradat"] for i in range(m["kata"][0], m["kata"][0] + m["kata"][1])}
        sisa = [w for i, w in enumerate(kata_ayat(s, a["no"]), 1) if i not in ada]
        if sisa:
            belum.append(f"{tag}: {len(sisa)} dari {n} kata belum dibahas: {' · '.join(sisa)}")

def lengkapi(d):
    """Tambahkan seluruh teks Arab & terjemahan dari data sumber (tidak pernah dari AI)."""
    s = d["surah"]
    ayat = []
    for a in d["ayat"]:
        w = kata_ayat(s, a["no"])
        t, fn = terjemah(s, a["no"])
        pk, i = [], 0
        for j, arti in a["per_kata"]:
            pk.append([" ".join(w[i:i+j]), arti]); i += j
        ayat.append({
            "no": a["no"], "no_arab": angka_arab(a["no"]), "arab": " ".join(w),
            "header": (f"⟪{a['no']}⟫💫 {w[0]}🌟" if len(w) == 1
                       else f"⟪{a['no']}⟫💫 {' '.join(w[:2])} ⋯⋯ ⇚ {w[-1]}🌟"),
            "terjemah": t, "catatan": fn, "per_kata": pk,
            "mufradat": [{"lafaz": potong(w, m["kata"]), "penjelasan": m["penjelasan"],
                          "rujukan": m.get("rujukan", [])} for m in a["mufradat"]],
            "tadabbur": a["tadabbur"], "mendalam": a["mendalam"],
            "cue_arab": potong(w, a["cue_arab"]), "cue_makna": a["cue_makna"],
        })
    return dict(inti=d["inti_tema"], ayat=ayat, penutup=d.get("penutup", {}))

def markdown(no, u):
    x, n = u["isi"], u["sampai"] - u["dari"] + 1
    L = [f"### **✍️ Sub-Tema {no} : Ayat {u['dari']}-{u['sampai']} ↠ ({n})**", f"➥ {u['judul']}" + (" _(pecahan)_" if u["pecahan"] else ""), "",
         "> **💫✧ Alur Memori Hafalan:** " + " → ".join(f"({a['no']}) {a['cue_makna']}" for a in x["ayat"]),
         ">", f"> **🏷️✧ Inti Tema:** {x['inti']}", ""]
    for a in x["ayat"]:
        L += [f"### **{a['header']}**", "&nbsp;", f"**{a['arab']}**", "", f"❝{a['terjemah']}❞", "", "**💡💬 Per Kata**"]
        L += [f"* {k} = {v}" for k, v in a["per_kata"]]
        L += ["", "#### **✍️🔍 INTISARI TAFSIR MUFRADAT**"]
        L += [f"➡️ Lafaz **{m['lafaz']}** {m['penjelasan']}" + (f" _({', '.join(m['rujukan'])})_" if m['rujukan'] else "") + "\n" for m in a["mufradat"]]
        L += [f"#### **🧠💭 TADABBUR AYAT {a['no']}**", a["tadabbur"], "", "**🔎 Tadabbur Mendalam**"]
        L += [f"➡️ **{m['judul']}:** {m['isi']}\n" for m in a["mendalam"]]
        L += ["---", ""]
    return "\n".join(L)

def bagi_part(tema, s, batas):
    if not batas:
        return [tema]
    akhir = {t["sampai"] for t in tema}
    cek(batas == sorted(set(batas)) and all(b in akhir for b in batas[:]) and batas[-1] < jumlah_ayat(s),
        f"bagian.json surah {s}: batas harus ayat terakhir suatu tema, urut, sebelum akhir surah")
    tepi = [0] + batas + [jumlah_ayat(s)]
    return [[t for t in tema if a < t["sampai"] <= b] for a, b in zip(tepi, tepi[1:])]

def baca_rujukan():
    """Daftar rujukan dari K7: bagian A-E untuk halaman, dan nama kitab per kode skrip."""
    bagian, nama = [], {}
    for blok in re.split(r"(?m)^## ", (ROOT / "knowledge/K7-sumber-rujukan.md").read_text(encoding="utf-8"))[1:]:
        judul, isi = blok.split("\n", 1)
        if not re.match(r"[A-E]\. ", judul):
            continue
        item, ket = [], ""
        for baris in (x.strip() for x in isi.splitlines()):
            if baris.startswith("|"):
                sel = [c.strip() for c in baris.strip("|").split("|")]
                if sel[-1] == "Akses" or set(sel[0]) <= {"-"}:
                    continue
                kitab, akses = sel[-2], sel[-1]
                kode = re.fullmatch(r"Skrip \((\w+)\)", akses)
                if kode:
                    nama[kode[1]] = kitab
                status = "tersedia untuk dibaca" if kode else "dipakai bila teksnya dilampirkan" if akses == "Lampiran" else akses.lower()
                item.append(dict(nama=kitab, status=status))
            elif baris.startswith("- ") and judul.startswith("E."):
                url = re.search(r"https?://[^\s,)]+", baris)
                teks = baris[2:].split(". Judul tema")[0]
                if url:
                    teks = teks[: teks.find("http")].rstrip(": ") or url[0]
                    if url[0].startswith("https://tanzil"):
                        teks = baris[2:].replace(f" ({url[0]})", "")
                item.append(dict(nama=teks.rstrip("."), url=url[0] if url else ""))
            elif baris and judul.startswith("D."):
                ket = baris.replace(", diambil dari `data/quran/kemenag.json`", "")
            elif baris and not ket:
                ket = baris
        bagian.append(dict(judul=judul[3:], ket=ket, item=item))
    cek(len(bagian) == 5 and bool(nama), "K7: bagian A-E tidak terbaca")
    return bagian, nama

def pratinjau(surah, arg, tpl, acuan, kitab):
    s, awal, akhir = arg
    cocok = [x for x in surah if x[0] == s]
    pilih = [u for _, _, tema, _ in cocok for t in tema for x in t["sub"] for u in x["unit"]
             if u.get("isi") and u["dari"] <= akhir and u["sampai"] >= awal]
    if not pilih:
        print(f"GAGAL: belum ada materi surah {s} ayat {awal}-{akhir} di data/tadabbur/"); sys.exit(1)
    _, nama, tema, _ = cocok[0]
    for t in tema:
        for x in t["sub"]:
            for u in x["unit"]:
                if u not in pilih:
                    u.pop("isi", None)
    kode = {r for u in pilih for a in u["isi"]["ayat"] for m in a["mufradat"] for r in m["rujukan"]}
    asing = sorted(kode - set(kitab))
    if asing:
        print(f"GAGAL VALIDASI: kode rujukan tidak ada di K7: {', '.join(asing)}"); sys.exit(1)
    dari, sampai = pilih[0]["dari"], pilih[-1]["sampai"]
    data = dict(s=s, nama=nama, jumlah=jumlah_ayat(s), tema=tema, part=0, nomor_tema=1,
                parts=[dict(href="pratinjau.html", dari=1, sampai=jumlah_ayat(s))],
                rujukan=dict(dibaca=[v for k, v in kitab.items() if k in kode], acuan=acuan))
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    waktu = datetime.now(timezone(timedelta(hours=8))).strftime("%d-%m-%Y %H.%M WITA")
    pita = (f'<div style="padding:8px 12px;background:#8a5a00;color:#fff;font-size:13px;text-align:center">'
            f'<b>PRATINJAU</b> · {html.escape(nama)} ayat {dari}–{sampai} · dibuat {waktu}<br>'
            f'Ayat di luar rentang ini sengaja tidak ditampilkan. Tanda hafal di sini hanya untuk uji coba.</div>')
    page = tpl.replace("{{TITLE}}", html.escape(f"Pratinjau {nama} {dari}-{sampai}")).replace("<body>", "<body>" + pita)
    # Buka langsung di unit yang ditinjau, dan pisahkan simpanan peramban dari halaman asli.
    page = page.replace('"hafal-"', '"pratinjau-hafal-"').replace('"akhir-"', '"pratinjau-akhir-"')
    page = page.replace("\nbuka();\n</script>", f'\nif (!location.hash) try {{ history.replaceState(null, "", "#u-{dari}"); }} catch(_){{}}\nbuka();\n</script>')
    page = page.replace("/*DATA*/null", js)
    out = ROOT / "pratinjau"; out.mkdir(exist_ok=True)
    (out / "pratinjau.html").write_text(page, encoding="utf-8")
    print(f"OK pratinjau/pratinjau.html (ayat {dari}-{sampai}, {len(page.encode())/1000:.0f} KB)")

def main():
    arg = None
    if sys.argv[1:]:
        if sys.argv[1] != "--pratinjau" or len(sys.argv) != 5 or not all(x.isdigit() for x in sys.argv[2:]):
            print("Pakai: build.py [--pratinjau <surah> <awal> <akhir>]"); sys.exit(2)
        arg = [int(x) for x in sys.argv[2:]]
    lines = peta_depag.MD.read_text(encoding="utf-8").splitlines()
    items, nama_k5, galat = peta_depag.parse(lines)
    errors.extend(peta_depag.cek(items, galat))
    batas = load(ROOT / "data/bagian.json")

    pilih = {int(f.stem) for f in (ROOT / "data/pecahan").glob("*.json")}
    pilih |= {int(d.name) for d in (ROOT / "data/tadabbur").glob("[0-9]*") if any(d.glob("*.json"))}
    surah = []
    for s in sorted(pilih):
        f = ROOT / f"data/pecahan/{s:03d}.json"
        tema = susun(s, items, load(f)["pecah"] if f.exists() else {})
        nama = re.sub(r" \(\d+ ayat\).*", "", nama_k5[s][4:])
        units = {f"{u['dari']:03d}-{u['sampai']:03d}": u for t in tema for x in t["sub"] for u in x["unit"]
                 if u["dari"] and u["sampai"]}
        for m in sorted((ROOT / f"data/tadabbur/{s:03d}").glob("*.json")):
            label = f"{s:03d}/{m.name}"
            if not cek(m.stem in units, f"{label}: tidak ada unit dengan rentang ini di peta/pecahan"):
                continue
            d, before = load(m), len(errors)
            cek_materi(d, s, units[m.stem], label)
            if len(errors) == before:
                units[m.stem]["isi"] = lengkapi(d)
        surah.append((s, nama, tema, bagi_part(tema, s, batas.get(str(s), []))))
    if errors:
        print("GAGAL VALIDASI:\n- " + "\n- ".join(errors)); sys.exit(1)

    # Di mode pratinjau hanya rentang yang ditinjau; di build penuh cukup jumlahnya.
    if arg:
        for x in belum:
            nama_berkas, no = x.split(":")[0].split(" ayat ")
            if int(nama_berkas[:3]) == arg[0] and arg[1] <= int(no) <= arg[2]:
                print("BELUM DIBAHAS", x)
    elif belum:
        print(f"Catatan: {len(belum)} ayat punya kata yang belum masuk mufradat (rinciannya di mode pratinjau)")
    tpl = (ROOT / "template/halaman.html").read_text(encoding="utf-8")
    body = []
    acuan, kitab = baca_rujukan()
    if arg:
        return pratinjau(surah, arg, tpl, acuan, kitab)
    for s, nama, tema, parts in surah:
        kode = {r for t in tema for x in t["sub"] for u in x["unit"] if u.get("isi")
                for a in u["isi"]["ayat"] for m in a["mufradat"] for r in m["rujukan"]}
        asing = sorted(kode - set(kitab))
        if asing:
            print(f"GAGAL VALIDASI: surah {s}: kode rujukan tidak ada di K7: {', '.join(asing)}"); sys.exit(1)
        rujukan = dict(dibaca=[v for k, v in kitab.items() if k in kode], acuan=acuan)
        folder = f"{s:03d}-{slug(nama)}"
        out = ROOT / "docs" / folder; out.mkdir(parents=True, exist_ok=True)
        for lama in out.glob("*.html"):
            lama.unlink()
        files = ["index.html"] if len(parts) == 1 else [f"part-{i}.html" for i in range(1, len(parts) + 1)]
        daftar = [dict(href=f, dari=p[0]["dari"], sampai=p[-1]["sampai"]) for f, p in zip(files, parts)]
        nomor_sub = {x["id"]: n for n, x in enumerate((x for t in tema for x in t["sub"]), 1)}
        body.append(f"<details open><summary>{s}. {html.escape(nama)}</summary>")
        for i, (file, part) in enumerate(zip(files, parts)):
            judul = f"{nama}" + (f" · Part {i+1}" if len(parts) > 1 else "")
            data = dict(s=s, nama=nama, jumlah=jumlah_ayat(s), tema=part, part=i, parts=daftar,
                        nomor_tema=tema.index(part[0]) + 1, rujukan=rujukan)
            js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
            page = tpl.replace("{{TITLE}}", html.escape(judul)).replace("/*DATA*/null", js)
            (out / file).write_text(page, encoding="utf-8")
            ukuran = len(page.encode())
            print(f"OK docs/{folder}/{file} ({ukuran/1000:.0f} KB)")
            if ukuran > BATAS_HALAMAN:
                print(f"SARAN: {folder}/{file} lebih dari 1 MB, pertimbangkan dipecah di data/bagian.json")
            for t in part:
                body.append(f"<h3>Ayat {t['dari']}–{t['sampai']}<br>{html.escape(t['judul'])}</h3><ul>")
                for x in t["sub"]:
                    for u in x["unit"]:
                        label = f"Ayat {u['dari']}–{u['sampai']} · {html.escape(u['judul'])}" + (" <small>(pecahan)</small>" if u["pecahan"] else "")
                        if u.get("isi"):
                            body.append(f'<li><a href="{folder}/{file}#u-{u["dari"]}">{label}</a></li>')
                            md = ROOT / "exports"; md.mkdir(exist_ok=True)
                            (md / f"{slug(nama)}-{u['dari']:03d}-{u['sampai']:03d}.md").write_text(markdown(nomor_sub[x["id"]], u), encoding="utf-8")
                        else:
                            body.append(f"<li class=belum>{label} (belum)</li>")
                body.append("</ul>")
            body.append(f'<p><a href="{folder}/{file}">Buka halaman {html.escape(judul)}</a></p>')
        body.append("</details>")
    portal = (ROOT / "template/portal.html").read_text(encoding="utf-8")
    (ROOT / "docs/index.html").write_text(portal.replace("<!--DAFTAR-->", "\n".join(body)), encoding="utf-8")
    print("OK docs/index.html")

if __name__ == "__main__":
    main()
