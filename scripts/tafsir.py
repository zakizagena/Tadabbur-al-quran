#!/usr/bin/env python3
"""Ambil teks tafsir Arab per ayat.  Pakai: python3 scripts/tafsir.py 55 1 4 [muyassar saddi ...]"""
import json, sys, urllib.request

BASE = "https://raw.githubusercontent.com/spa5k/tafsir_api/main/tafsir"
ED = {
    "muyassar": "ar-tafsir-muyassar", "katsir": "ar-tafsir-ibn-kathir",
    "saddi": "ar-tafseer-al-saddi", "baghawi": "ar-tafsir-al-baghawi",
    "qurthubi": "ar-tafseer-al-qurtubi", "thabari": "ar-tafsir-al-tabari",
    "jalalain": "ar-tafsir-al-jalalayn", "syinqithi": "adwa-al-bayan",
    "syaukani": "fath-al-qadir-al-shawkani", "gharib": "ar-gharib-al-quran-ibn-qutayba",
}
s, x, y = map(int, sys.argv[1:4])
for nama in sys.argv[4:] or ["muyassar", "saddi", "katsir"]:
    for a in range(x, y + 1):
        try:
            with urllib.request.urlopen(f"{BASE}/{ED[nama]}/{s}/{a}.json", timeout=30) as r:
                print(f"\n===== {nama} {s}:{a} =====\n{json.load(r)['text']}")
        except Exception as e:
            print(f"\n===== {nama} {s}:{a} : TIDAK TERSEDIA ({e}) =====")
