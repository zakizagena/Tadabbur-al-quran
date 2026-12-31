#!/usr/bin/env python3
"""Validasi peta + data tadabbur, lalu rakit HTML, Markdown (Notion), dan indeks portal.
Pakai: python3 scripts/build.py            (semua)
"""
import html, json, re, sys
from common import ROOT, load, jumlah_ayat, kata_ayat, terjemah, angka_arab, slug

errors = []
def cek(ok, msg):
    if not ok:
        errors.append(msg)
    return ok

def sambung(blok, awal, akhir, label):
    n = awal
    for b in blok:
        cek(b["dari"] == n, f"{label} {b['no']}: mulai ayat {b['dari']}, seharusnya {n}")
        cek(b["sampai"] >= b["dari"], f"{label} {b['no']}: rentang terbalik")
        n = b["sampai"] + 1
    cek(n == akhir + 1, f"{label}: berakhir di ayat {n-1}, seharusnya {akhir}")

def cek_peta(p):
    s = p["surah"]
    sambung(p["tema"], 1, jumlah_ayat(s), f"surah {s} tema")
    for t in p["tema"]:
        if cek(bool(t.get("sub")), f"surah {s} tema {t['no']}: belum punya sub-tema"):
            sambung(t["sub"], t["dari"], t["sampai"], f"surah {s} sub-tema")

def cek_tadabbur(d, peta, nama_file):
    s = d["surah"]
    sub = next((x for t in peta.get(s, {}).get("tema", []) for x in t["sub"] if x["no"] == d["sub"]), None)
    if cek(sub is not None, f"{nama_file}: sub-tema {d['sub']} tidak ada di peta surah {s}"):
        cek((sub["dari"], sub["sampai"]) == (d["dari"], d["sampai"]), f"{nama_file}: rentang beda dengan peta")
    cek([a["no"] for a in d["ayat"]] == list(range(d["dari"], d["sampai"] + 1)),
        f"{nama_file}: daftar ayat tidak lengkap/tidak urut")
    for a in d["ayat"]:
        n = len(kata_ayat(s, a["no"]))
        tag = f"{nama_file} ayat {a['no']}"
        cek(sum(j for j, _ in a["per_kata"]) == n, f"{tag}: per_kata mencakup {sum(j for j,_ in a['per_kata'])} dari {n} kata")
        cek(all(j > 0 and arti.strip() for j, arti in a["per_kata"]), f"{tag}: per_kata kosong")
        for r in [a["cue_arab"]] + [m["kata"] for m in a["mufradat"]]:
            cek(r[0] >= 1 and r[1] >= 1 and r[0] + r[1] - 1 <= n, f"{tag}: indeks kata {r} di luar ayat")
        for k in ("cue_makna", "tadabbur", "mendalam", "mufradat"):
            cek(bool(a.get(k)), f"{tag}: '{k}' kosong")

def potong(w, r):
    return " ".join(w[r[0] - 1 : r[0] - 1 + r[1]])

def lengkapi(d):
    """Tambahkan seluruh teks Arab & terjemahan dari data sumber (tidak pernah dari AI)."""
    s = d["surah"]
    out = dict(d, ayat=[])
    for a in d["ayat"]:
        w = kata_ayat(s, a["no"])
        t, fn = terjemah(s, a["no"])
        pk, i = [], 0
        for j, arti in a["per_kata"]:
            pk.append([" ".join(w[i:i+j]), arti]); i += j
        out["ayat"].append({
            "no": a["no"], "no_arab": angka_arab(a["no"]), "arab": " ".join(w),
            "header": (f"⟪{a['no']}⟫💫 {w[0]}🌟" if len(w) == 1
                       else f"⟪{a['no']}⟫💫 {' '.join(w[:2])} ⋯⋯ ⇚ {w[-1]}🌟"),
            "terjemah": t, "catatan": fn, "per_kata": pk,
            "mufradat": [{"lafaz": potong(w, m["kata"]), "penjelasan": m["penjelasan"],
                          "rujukan": m.get("rujukan", [])} for m in a["mufradat"]],
            "tadabbur": a["tadabbur"], "mendalam": a["mendalam"],
            "cue_arab": potong(w, a["cue_arab"]), "cue_makna": a["cue_makna"],
        })
    return out

def markdown(x):
    n = x["sampai"] - x["dari"] + 1
    L = [f"### **✍️ Sub-Tema {x['sub']} : Ayat {x['dari']}-{x['sampai']} ↠ ({n})**", f"➥ {x['judul']}", "",
         "> **💫✧ Alur Memori Hafalan:** " + " → ".join(f"({a['no']}) {a['cue_makna']}" for a in x["ayat"]),
         ">", f"> **🏷️✧ Inti Tema:** {x['inti_tema']}", ""]
    for a in x["ayat"]:
        L += [f"### **{a['header']}**", "&nbsp;", f"**{a['arab']}**", "", f"❝{a['terjemah']}❞", "", "**💡💬 Per Kata**"]
        L += [f"* {k} = {v}" for k, v in a["per_kata"]]
        L += ["", "#### **✍️🔍 INTISARI TAFSIR MUFRADAT**"]
        L += [f"➡️ Lafaz **{m['lafaz']}** {m['penjelasan']}" + (f" _({', '.join(m['rujukan'])})_" if m['rujukan'] else "") + "\n" for m in a["mufradat"]]
        L += [f"#### **🧠💭 TADABBUR AYAT {a['no']}**", a["tadabbur"], "", "**🔎 Tadabbur Mendalam**"]
        L += [f"➡️ **{m['judul']}:** {m['isi']}\n" for m in a["mendalam"]]
        L += ["---", ""]
    return "\n".join(L)

def main():
    peta = {}
    for f in sorted((ROOT / "data/peta").glob("*.json")):
        p = load(f); cek_peta(p); peta[p["surah"]] = p
    data = []
    for f in sorted((ROOT / "data/tadabbur").glob("*.json")):
        d = load(f); before = len(errors)
        cek_tadabbur(d, peta, f.name)
        if len(errors) == before:
            data.append(d)
    if errors:
        print("GAGAL VALIDASI:\n- " + "\n- ".join(errors)); sys.exit(1)

    tpl = (ROOT / "template/halaman.html").read_text(encoding="utf-8")
    pages = {}
    for d in data:
        p = peta[d["surah"]]
        x = lengkapi(dict(d, nama=p["nama"]))
        folder = f"{d['surah']:03d}-{slug(p['nama'])}"
        name = f"{slug(p['nama'])}-sub-tema-{d['sub'].replace('.', '-')}"
        out = ROOT / "docs" / folder; out.mkdir(parents=True, exist_ok=True)
        js = json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")
        title = f"{p['nama']} {d['dari']}–{d['sampai']} · Sub-Tema {d['sub']}"
        page = tpl.replace("{{TITLE}}", html.escape(title)).replace("/*DATA*/null", js)
        (out / f"{name}.html").write_text(page, encoding="utf-8")
        md = ROOT / "exports"; md.mkdir(exist_ok=True)
        (md / f"{name}.md").write_text(markdown(x), encoding="utf-8")
        pages[(d["surah"], d["sub"])] = f"{folder}/{name}.html"
        print("OK", f"docs/{folder}/{name}.html")

    body = []
    for s, p in sorted(peta.items()):
        body.append(f"<details><summary>{s}. {html.escape(p['nama'])}</summary>")
        for t in p["tema"]:
            body.append(f"<h3>Tema {t['no']} · Ayat {t['dari']}–{t['sampai']}<br>{html.escape(t['judul'])}</h3><ul>")
            for u in t["sub"]:
                label = f"{u['no']} · Ayat {u['dari']}–{u['sampai']} · {html.escape(u['judul'])}"
                href = pages.get((s, u["no"]))
                body.append(f'<li><a href="{href}">{label}</a></li>' if href else f"<li class=belum>{label} (belum)</li>")
            body.append("</ul>")
        body.append("</details>")
    portal = (ROOT / "template/portal.html").read_text(encoding="utf-8")
    (ROOT / "docs/index.html").write_text(portal.replace("<!--DAFTAR-->", "\n".join(body)), encoding="utf-8")
    print("OK docs/index.html")

if __name__ == "__main__":
    main()
