# -*- coding: utf-8 -*-
"""Kaynaklı yerel araştırma notları (data/research/*.json).

Her anahtar bir bölge slug'ı (örn. "bodrum") veya il sayfası için "il:<slug>":
  bolge     : bölgeyi tanıtan iki paragraf
  notlar    : {"hospitality"|"timber"|"furniture"|"architecture": paragraf} — lokasyon-hizmet sayfasının yerel içeriği
  sss       : [[soru, cevap], ...] — bölge sayfası SSS
  kaynaklar : bilgilerin doğrulandığı kaynak URL'leri (sayfada listelenir)
Bir kategori için not yoksa o bölgede o kategoride lokasyon-hizmet sayfası üretilmez."""
import glob, json, os

RESEARCH = {}
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "research", "*.json"))):
    with open(_f, encoding="utf-8") as fh:
        for k, v in json.load(fh).items():
            v.setdefault("bolge", []); v.setdefault("notlar", {}); v.setdefault("sss", []); v.setdefault("kaynaklar", [])
            RESEARCH[k] = v
