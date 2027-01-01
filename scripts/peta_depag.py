#!/usr/bin/env python3
"""Kelola knowledge/K5-peta-daftar-isi.md (sumber tunggal rentang ayat per tema).
Setiap dijalankan juga merakit docs/peta.html dan knowledge/K6-peta-daftar-isi-depag.md.
  python3 scripts/peta_depag.py                 cek lalu rakit docs/peta.html
  python3 scripts/peta_depag.py terap ubah.txt  terapkan perintah, cek, rakit
Perintah (satu per baris):
  024.02 = 35-40          isi rentang ('11-?' bila akhir belum tahu, '?' mengosongkan)
  024.02 judul = Teks     ganti judul persis dari mushaf (tanda ~ hilang)
  024.02 ok               judul sudah cocok dengan mushaf
  024.01 + [11-26] Teks   tambah subtema di bawah 024.01
  024 + [1-10] Teks       tambah tema di surah 024
  ^ + [1-5] Teks          tambah subtema di bawah tema yang baru saja ditambahkan
  024.03 hapus
"""
import json, re, sys
from common import ROOT, jumlah_ayat

MD = ROOT / "knowledge/K5-peta-daftar-isi.md"
RE_SURAH = re.compile(r"^## (\d{3}) ")
RE_ITEM = re.compile(r"^(  )?- (\d{3}\.\d{2}) \[([^\]]*)\] (.*?)( ~)?( \{hlm [^}]*\})?$")
RENTANG = r"\?|\d+-(?:\d+|\?)"

def parse(lines):
    items, nama, galat, s = [], {}, [], None
    for i, l in enumerate(lines):
        if m := RE_SURAH.match(l):
            s = int(m[1]); nama[s] = l[3:]
        elif m := RE_ITEM.match(l):
            r = m[3].replace("–", "-").replace(" ", "")
            if not re.fullmatch(RENTANG, r):
                galat.append(f"{m[2]}: rentang '{m[3]}' tidak dikenali"); r = "?"
            d, _, k = r.partition("-")
            items.append(dict(baris=i, s=s, id=m[2], sub=bool(m[1]), judul=m[4], ringkas=bool(m[5]),
                              hlm=(m[6] or "")[6:-1], dari=int(d) if d.isdigit() else None,
                              sampai=int(k) if k.isdigit() else None))
        elif s and re.match(r"^\s*- ", l):
            galat.append(f"baris {i+1}: format salah: {l.strip()}")
    return items, nama, galat

def cek(items, galat):
    induk, saudara, ids = None, {}, set()
    for x in items:
        t, n = x["id"], jumlah_ayat(x["s"])
        if t in ids: galat.append(f"{t}: ID ganda")
        ids.add(t)
        if not x["sub"]: induk = x
        d, k = x["dari"], x["sampai"]
        for v in (d, k):
            if v is not None and not 1 <= v <= n: galat.append(f"{t}: ayat {v} di luar 1-{n}")
        if d and k and d > k: galat.append(f"{t}: rentang terbalik")
        p = induk if x["sub"] else None
        if p and p["s"] == x["s"] and p["dari"] and p["sampai"] and d and k and (d < p["dari"] or k > p["sampai"]):
            galat.append(f"{t}: keluar dari rentang tema {p['id']}")
        if d and k:
            key = (x["s"], p["id"] if p else None)
            for y in saudara.get(key, []):
                if d <= y["sampai"] and y["dari"] <= k: galat.append(f"{t}: tumpang tindih dengan {y['id']}")
            saudara.setdefault(key, []).append(x)
    return galat

def baris(x):
    d, k = x["dari"], x["sampai"]
    r = f"{d}-{k or '?'}" if d else "?"
    return (("  " if x["sub"] else "") + f"- {x['id']} [{r}] {x['judul']}" + (" ~" if x["ringkas"] else "")
            + (f" {{hlm {x['hlm']}}}" if x["hlm"] else ""))

def rentang(teks):
    r = teks.replace("–", "-").replace(" ", "")
    if not re.fullmatch(RENTANG, r): raise ValueError(f"rentang '{teks}' tidak dikenali")
    d, _, k = r.partition("-")
    return (int(d) if d.isdigit() else None), (int(k) if k.isdigit() else None)

def rapikan(lines):
    """Urutkan saudara menurut ayat awal hanya bila semuanya sudah berentang; selain itu urutan daftar isi dipertahankan."""
    awal = lambda l: int(m[1]) if (m := re.search(r"\[(\d+)-", l)) else None
    def urut(grup):
        if any(awal(g[0]) is None for g in grup): return list(grup)
        return sorted(grup, key=lambda g: awal(g[0]))
    out, i = [], 0
    while i < len(lines):
        if not lines[i].lstrip().startswith("- "):
            out.append(lines[i]); i += 1; continue
        grup = []
        while i < len(lines) and lines[i].lstrip().startswith("- "):
            if lines[i].startswith("  ") and grup: grup[-1].append(lines[i])
            else: grup.append([lines[i]])
            i += 1
        for g in urut(grup):
            out.append(g[0]); out += [x for s in urut([[c] for c in g[1:]]) for x in s]
    return out

def terap(lines, perintah):
    terakhir = None
    for p in (q.strip() for q in perintah.splitlines()):
        if not p or p.startswith("#"): continue
        items, nama, _ = parse(lines)
        byid = {x["id"]: x for x in items}
        if m := re.fullmatch(r"(\^|\d{3}(?:\.\d{2})?) \+ \[([^\]]*)\] (.+)", p):
            ref, (d, k) = m[1], rentang(m[2])
            if ref == "^":
                if not terakhir: raise ValueError(f"'^' tanpa tema baru sebelumnya: {p}")
                ref = terakhir
            s = int(ref[:3])
            urut = max([int(x["id"][4:]) for x in items if x["s"] == s], default=0) + 1
            if "." in ref:
                i = byid[ref]["baris"] + 1
                while i < len(lines) and lines[i].startswith("  - "): i += 1
            else:
                i = next(n for n, l in enumerate(lines) if (h := RE_SURAH.match(l)) and int(h[1]) == s) + 1
                while i < len(lines) and lines[i].lstrip().startswith("- "): i += 1
            lines.insert(i, baris(dict(sub="." in ref, id=f"{s:03d}.{urut:02d}", judul=m[3].strip(),
                                       ringkas=False, hlm="", dari=d, sampai=k)))
            if "." not in ref: terakhir = f"{s:03d}.{urut:02d}"
            continue
        m = re.fullmatch(r"(\d{3}\.\d{2}) (= .+|judul = .+|ok|hapus)", p)
        if not m or m[1] not in byid: raise ValueError(f"perintah tidak dikenali: {p}")
        x, a = byid[m[1]], m[2]
        if a == "hapus": del lines[x["baris"]]; continue
        if a == "ok": x["ringkas"] = False
        elif a.startswith("judul = "): x["judul"], x["ringkas"] = a[8:].strip(), False
        else: x["dari"], x["sampai"] = rentang(a[2:])
        lines[x["baris"]] = baris(x)
    return rapikan(lines)

K6 = ROOT / "knowledge/K6-peta-daftar-isi-depag.md"
def rakit_k6(items, nama):
    penuh = lambda g: sum(1 for x in g if x["dari"] and x["sampai"])
    out = ["# K6. Peta Tema Al-Qur'an dan Rentang Ayat (Depag)", "",
           "Berkas ini dirakit otomatis dari K5 oleh `scripts/peta_depag.py`. **Jangan diedit langsung**; "
           "isi rentang lewat formulir `docs/peta.html`.", "",
           "- Baris **tebal** = tema; baris berawalan ↳ = subtema.",
           "- Ayat `?` = belum diisi; `11-?` = ayat akhir belum diketahui.",
           "- *(pecahan)* = entri tanpa halaman Daftar Judul, yaitu bukan judul dari daftar Depag.",
           "- Hlm = halaman awal judul di mushaf terjemahan. Muqaddimah dan Penutup tidak dimasukkan.", "",
           f"**Progres:** {penuh(items)} dari {len(items)} entri sudah berentang lengkap."]
    kepala = {s: re.fullmatch(r"\d{3} (.*?) \(\d+ ayat\) · Juz (\d+)(?:-(\d+))?", n) for s, n in nama.items()}
    out += ["", "## Indeks Juz", "", "| Juz | Surah |", "|---|---|"]
    for j in range(1, 31):
        isi = [f"{s:03d} {m[1]}" for s, m in sorted(kepala.items()) if int(m[2]) <= j <= int(m[3] or m[2])]
        out.append(f"| {j} | {', '.join(isi)} |")
    for s, n in sorted(nama.items()):
        g = [x for x in items if x["s"] == s]
        m = kepala[s]
        juz = f"Juz {m[2]}" + (f"-{m[3]}" if m[3] else "")
        out += ["", f"## {s:03d}. {m[1]}", "",
                f"{jumlah_ayat(s)} ayat · {juz} · terisi {penuh(g)}/{len(g)}"]
        if not g:
            out += ["", "Belum ada tema di Daftar Judul."]
            continue
        out += ["", "| ID | Tema / Subtema | Ayat | Hlm |", "|---|---|---|---|"]
        for x in g:
            judul = x["judul"].replace("|", "\\|")
            judul = f"↳ {judul}" if x["sub"] else f"**{judul}**"
            if not x["hlm"]: judul += " *(pecahan)*"
            if x["ringkas"]: judul += " ~"
            r = f"{x['dari']}-{x['sampai'] or '?'}" if x["dari"] else "?"
            out.append(f"| {x['id']} | {judul} | {r} | {x['hlm'].replace('hlm ', '')} |")
    K6.write_text("\n".join(out) + "\n", encoding="utf-8")

def main():
    lines = MD.read_text(encoding="utf-8").splitlines()
    if len(sys.argv) > 2 and sys.argv[1] == "terap":
        lines = terap(lines, open(sys.argv[2], encoding="utf-8").read())
    items, nama, galat = parse(lines)
    if cek(items, galat):
        print("GAGAL (tidak ada yang disimpan):\n- " + "\n- ".join(galat)); sys.exit(1)
    MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    data = [dict(s=s, nama=n, ayat=jumlah_ayat(s),
                 item=[{k: x[k] for k in ("id", "sub", "judul", "ringkas", "hlm", "dari", "sampai")}
                       for x in items if x["s"] == s]) for s, n in sorted(nama.items())]
    tpl = (ROOT / "template/peta.html").read_text(encoding="utf-8")
    js = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    (ROOT / "docs/peta.html").write_text(tpl.replace("/*DATA*/null", js), encoding="utf-8")
    rakit_k6(items, nama)
    penuh = sum(1 for x in items if x["dari"] and x["sampai"])
    print(f"OK: {len(nama)} surah, {len(items)} entri, {penuh} rentang lengkap, "
          f"{sum(x['ringkas'] for x in items)} judul belum diverifikasi")

if __name__ == "__main__":
    main()
