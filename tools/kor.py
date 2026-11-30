#!/usr/bin/env python3
"""Bir alıştırma dosyasını cevap ve çözümleri silinmiş olarak yazdırır (kör çözüm denetimi için).
Kullanım: python3 tools/kor.py <yol>      (yol: mufredat.json'daki 'yol' ya da denemeler/<ders-id>/NN, uzantısız)"""
import re, sys, pathlib
K = pathlib.Path(__file__).resolve().parent.parent
yol = K / (sys.argv[1] + ".alistirma.md")
if not yol.exists(): yol = K / (sys.argv[1] + ".md")   # deneme dosyası: denemeler/<ders-id>/NN
s = yol.read_text(encoding="utf8")
s = re.sub(r"^(### Soru \d+)[^\n]*", r"\1", s, flags=re.M) if "denemeler/" in sys.argv[1] else s   # konu etiketi ipucu vermesin
print(re.sub(r"\*\*Cevap:\*\*.*?(?=^#{2,3} |\Z)", "\n", s, flags=re.S | re.M))
