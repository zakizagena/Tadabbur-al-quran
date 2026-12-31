import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_cache = {}

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def _db(name):
    if name not in _cache:
        _cache[name] = load(ROOT / "data" / "quran" / name)
    return _cache[name]

def jumlah_ayat(s):
    return len(_db("tanzil-uthmani.json")[str(s)])

def kata_ayat(s, a):
    """Daftar kata Utsmani satu ayat. Basmalah pembuka surah (selain 1 dan 9) dipisahkan."""
    w = _db("tanzil-uthmani.json")[str(s)][a - 1]["text"].split()
    if a == 1 and s not in (1, 9):
        w = w[4:]
    return w

def terjemah(s, a):
    """(terjemahan tanpa penanda catatan kaki, catatan kaki)"""
    v = _db("kemenag.json")[str(s)][a - 1]
    t = re.sub(r"(?<=[^\s\d])\d+\)", "", v["translation"])
    return t.strip(), v.get("footnotes", "")

def angka_arab(n):
    return str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))

def slug(nama):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"['’`]", "", nama.lower())).strip("-")
