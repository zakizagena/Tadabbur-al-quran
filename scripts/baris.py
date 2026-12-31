"""Perkiraan jumlah baris mushaf Utsmani Madinah 15 baris: python3 scripts/baris.py <surah> <awal> <akhir>

Dihitung dari jumlah huruf (rata-rata seluruh mushaf), bukan data tata letak,
sehingga hasilnya ditandai "±".
"""
import sys, unicodedata
from common import _db

# 604 halaman x 15 baris, dikurangi kira-kira baris judul surah dan basmalah
BARIS_AYAT = 8830

def huruf(t):
    return sum(unicodedata.category(c) == "Lo" for c in t)

def main(s, a, b):
    q = _db("tanzil-uthmani.json")
    per = sum(huruf(v["text"]) for x in q.values() for v in x) / BARIS_AYAT
    total = 0
    for v in q[str(s)][a - 1:b]:
        teks = v["text"].split()
        if v["verse"] == 1 and s not in (1, 9):
            teks = teks[4:]
        n = huruf(" ".join(teks)) / per
        total += n
        print(f'{s}:{v["verse"]}  ±{n:.1f}')
    print(f"Total ±{total:.1f} baris")

if __name__ == "__main__":
    main(*map(int, sys.argv[1:4]))
