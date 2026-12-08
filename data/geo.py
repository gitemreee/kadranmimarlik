# -*- coding: utf-8 -*-
"""Türkiye coğrafi veri tabanı: 81 il + 973 ilçe (data/source, MIT lisanslı turkey-neighbourhoods veri seti).
İl düzeyinde coğrafi bölge, deniz kıyısı, iklim ve turizm/ticari potansiyel tahmini sınıfları eklenir.
Potansiyel sınıfları kaba önceliklendirme içindir; istatistik değildir."""
import json, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source")

def slugify(s):
    tr = str.maketrans({"ç": "c", "Ç": "c", "ğ": "g", "Ğ": "g", "ı": "i", "I": "i", "İ": "i", "ö": "o", "Ö": "o", "ş": "s", "Ş": "s", "ü": "u", "Ü": "u", "â": "a", "î": "i", "û": "u"})
    s = s.translate(tr).lower()
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

REGION = {}
for codes, name in [
    ("34 22 39 59 17 41 77 54 11 16 10", "Marmara"),
    ("35 45 09 20 48 03 43 64", "Ege"),
    ("07 15 32 33 01 80 31 46", "Akdeniz"),
    ("06 42 70 68 51 50 40 71 38 58 66 26 18", "İç Anadolu"),
    ("67 74 37 57 55 52 28 61 53 08 69 29 60 05 19 14 81 78", "Karadeniz"),
    ("25 24 75 36 76 04 65 13 49 12 62 23 44 30", "Doğu Anadolu"),
    ("27 02 63 21 47 72 56 73 79", "Güneydoğu Anadolu"),
]:
    for c in codes.split():
        REGION[c] = name

# Kıyısı olan iller ve deniz
SEA = {"34": "Marmara / Karadeniz", "22": "Ege", "39": "Karadeniz", "59": "Marmara", "17": "Ege / Marmara", "41": "Marmara", "77": "Marmara",
       "54": "Karadeniz", "16": "Marmara", "10": "Ege / Marmara", "35": "Ege", "09": "Ege", "48": "Ege / Akdeniz", "07": "Akdeniz", "33": "Akdeniz",
       "01": "Akdeniz", "31": "Akdeniz", "67": "Karadeniz", "74": "Karadeniz", "37": "Karadeniz", "57": "Karadeniz", "55": "Karadeniz", "52": "Karadeniz",
       "28": "Karadeniz", "61": "Karadeniz", "53": "Karadeniz", "08": "Karadeniz", "81": "Karadeniz"}

CLIMATE = {"Marmara": "ılıman, nemli kışlar", "Ege": "Akdeniz iklimi; sıcak-kuru yaz, ılık-yağışlı kış", "Akdeniz": "sıcak ve uzun yaz, yüksek UV, ılık kış",
           "İç Anadolu": "karasal; soğuk kış, don-çözülme döngüsü, kuru yaz", "Karadeniz": "yıl boyu yağışlı ve nemli",
           "Doğu Anadolu": "sert karasal; uzun ve çok soğuk kış", "Güneydoğu Anadolu": "çok sıcak ve kuru yaz"}

# Kaba potansiyel sınıfları (3 yüksek, 2 orta, 1 düşük) — önceliklendirme amaçlı
TOURISM = {c: 3 for c in "07 48 34 35 50 09".split()}
TOURISM.update({c: 2 for c in "10 17 54 41 14 16 25 38 61 53 33 31 06 20 27 63 47 08".split()})
COMMERCIAL = {c: 3 for c in "34 06 35 16 07 41".split()}
COMMERCIAL.update({c: 2 for c in "01 27 42 33 38 54 59 55 26 20 21 61".split()})

def load():
    cities = json.load(open(os.path.join(SRC, "cityList.json"), encoding="utf-8"))
    dists = json.load(open(os.path.join(SRC, "districtsByCityCode.json"), encoding="utf-8"))
    out = []
    for c in cities:
        code = c["code"]
        reg = REGION[code]
        out.append({
            "code": code, "name": c["name"], "slug": slugify(c["name"]), "region": reg, "sea": SEA.get(code, ""),
            "climate": CLIMATE[reg], "tourism": TOURISM.get(code, 1), "commercial": COMMERCIAL.get(code, 1),
            "districts": [{"name": d, "slug": slugify(d)} for d in dists[code]],
        })
    return out

DISTANCES = json.load(open(os.path.join(SRC, "distances.json"), encoding="utf-8"))
PROVINCES = load()
BY_CODE = {p["code"]: p for p in PROVINCES}
BY_SLUG = {p["slug"]: p for p in PROVINCES}
assert len(PROVINCES) == 81 and len(REGION) == 81
