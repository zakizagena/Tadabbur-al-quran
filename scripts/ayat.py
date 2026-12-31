#!/usr/bin/env python3
"""Cetak ayat beserta nomor tiap kata.  Pakai: python3 scripts/ayat.py 55 1 4"""
import sys
from common import kata_ayat, terjemah

s, x, y = map(int, sys.argv[1:4])
for a in range(x, y + 1):
    w = kata_ayat(s, a)
    print(f"\n[{s}:{a}] {len(w)} kata\n  " + " | ".join(f"{i}:{k}" for i, k in enumerate(w, 1)))
    t, fn = terjemah(s, a)
    print("  Terjemah:", t)
    if fn:
        print("  Catatan:", fn)
