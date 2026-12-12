#!/usr/bin/env python3
"""Ders ve alıştırma dosyalarının biçimini denetler. Hata varsa 1 ile çıkar."""
import json, re, sys, pathlib, collections
from fractions import Fraction
K = pathlib.Path(__file__).resolve().parent.parent
hata, sayac = [], collections.Counter()
def sorular(metin):
    return re.split(r"^### Soru[^\n]*\n", metin, flags=re.M)[1:]
BOLUMLER = ('<div class="giris" dir="rtl" lang="ar">', "**Bu dersin sonunda:**", "## Önce hatırla", "## ÖSYM tuzakları",
            "## Kendini dene", "## Özet kartı", "## Sonraki adım")
GORSEL = re.compile(r"!\[[^\]]*\]\(([^ )]+)")
def sayi(s):
    """Seçenek tek bir sayıysa değeri (kesir, ondalık virgül, binlik nokta ya da boşluk, sade köklü biçim: p ± q√n, q√n/r), değilse None."""
    s = s.strip().strip("$").strip().replace("−", "-").replace("{,}", ",").replace("\\,", "").replace(" ", "")
    s = re.sub(r"^(-?)\\[dt]?frac\{(\d+)\}\{(\d+)\}$", r"\1\2/\3", s)
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s): s = s.replace(".", "")
    if re.fullmatch(r"-?\d+(,\d+)?", s): return Fraction(s.replace(",", "."))
    if re.fullmatch(r"-?\d+/0*[1-9]\d*", s): return Fraction(s)
    m = re.fullmatch(r"(-?\d+)?([+-]?)(\d*)\\sqrt\{(\d+)\}", s) or re.fullmatch(r"()(-?)\\[dt]?frac\{(\d*)\\sqrt\{(\d+)\}\}\{(0*[1-9]\d*)\}", s)
    if m:
        p, isaret, q, n = m.group(1), m.group(2), m.group(3), int(m.group(4)); payda = int(m.group(5)) if m.lastindex == 5 else 1
        if p and not isaret: p, q = None, p   # "2\sqrt{5}" ya da "-2\sqrt{5}": baştaki sayı katsayıdır
        return int(p or 0) + (-1 if isaret == "-" else 1) * int(q or 1) * n ** 0.5 / payda
def sira_denetle(ad, i, b):
    """Beş seçeneğin hepsi tek bir sayıysa küçükten büyüğe dizilmiş olmalı (ÖSYM düzeni)."""
    v = [sayi(t) for t in re.findall(r"^[A-E]\) (.*?) *$", b, flags=re.M)]
    if len(v) == 5 and None not in v and v != sorted(v): hata.append(f"{ad} soru {i}: sayı seçenekleri küçükten büyüğe sıralı değil")
def gorselleri_denetle(ad, metin):
    for g in GORSEL.findall(metin):
        if not (K / g).exists(): hata.append(f"{ad}: görsel dosyası yok ({g})")
for d in json.loads((K / "data/mufredat.json").read_text(encoding="utf8")):
    for k in d["konular"]:
        for a in k["altkonular"]:
            ders, alis = K / (a["yol"] + ".md"), K / (a["yol"] + ".alistirma.md")
            if ders.exists() != alis.exists():
                hata.append(f"{a['yol']}: ders ve alıştırma birlikte olmalı")
            if ders.exists():   # ders yapısı: ön madde, Arapça giriş kutusu, bölümler, görsel sayısı
                m = ders.read_text(encoding="utf8"); on = m.split("---\n")[1] if m.startswith("---\n") else ""
                for anahtar in ("baslik", "ders", "sure", "kaynak", "guncelleme"):
                    if not re.search(rf"^{anahtar}:\s*\S", on, flags=re.M): hata.append(f"{ders.name}: ön maddede {anahtar} yok")
                for bolum in BOLUMLER:
                    if bolum not in m: hata.append(f"{ders.name}: '{bolum}' yok")
                giris = re.search(r'<div class="giris"[^>]*>(.*?)</div>', m, flags=re.S)
                if giris and "$" in giris.group(1): hata.append(f"{ders.name}: Arapça giriş kutusunda formül ($) var; sözle anlat")
                enaz_gorsel = 2 if "matematik" in d["id"] else 3
                if len(GORSEL.findall(m)) < enaz_gorsel: hata.append(f"{ders.name}: {len(GORSEL.findall(m))} görsel var, en az {enaz_gorsel} olmalı")
            for dosya in (ders, alis):
                if dosya.exists(): gorselleri_denetle(dosya.name, dosya.read_text(encoding="utf8"))
            for dosya, enaz in ((ders, 3), (alis, 10)):
                if not dosya.exists(): continue
                m = dosya.read_text(encoding="utf8")
                if not m.startswith("---\n"): hata.append(f"{dosya.name}: ön madde yok")
                s = sorular(m)
                if len(s) < enaz: hata.append(f"{dosya.name}: {len(s)} soru var, en az {enaz} olmalı")
                for i, b in enumerate(s, 1):
                    b = re.split(r"^## ", b, flags=re.M)[0]
                    sec = re.findall(r"^([A-E])\) ", b, flags=re.M)
                    c = re.search(r"\*\*Cevap:\*\*\s*([A-E])\s*$", b, flags=re.M)
                    if sec != list("ABCDE"): hata.append(f"{dosya.name} soru {i}: seçenekler A–E değil ({''.join(sec)})")
                    if not c: hata.append(f"{dosya.name} soru {i}: **Cevap:** yok")
                    elif dosya is alis: sayac[c.group(1)] += 1
                    if "**Çözüm:**" not in b: hata.append(f"{dosya.name} soru {i}: **Çözüm:** yok")
                    sira_denetle(dosya.name, i, b)
                if m.count("$") % 2: hata.append(f"{dosya.name}: eşleşmeyen $ işareti")
# Denemeler: soru sayısı ön maddeyle uyumlu, her soruda A–E, cevap, çözüm ve konu etiketi; harfler dengeli
for dosya in sorted((K / "denemeler").glob("*/*.md")):
    m = dosya.read_text(encoding="utf8"); ad = f"{dosya.parent.name}/{dosya.name}"
    on = dict(l.split(":", 1) for l in m.split("---\n")[1].strip().splitlines() if ":" in l) if m.startswith("---\n") else {}
    s = sorular(m); harf = collections.Counter()
    if not on.get("soru", "").strip().isdigit() or int(on["soru"]) != len(s): hata.append(f"{ad}: ön maddede soru={on.get('soru')}, dosyada {len(s)} soru")
    for anahtar in ("baslik", "ders", "test", "sure"):
        if not on.get(anahtar, "").strip(): hata.append(f"{ad}: ön maddede {anahtar} yok")
    if len(re.findall(r"^### Soru \d+ · \S", m, flags=re.M)) != len(s): hata.append(f"{ad}: her soru başlığı '### Soru N · Konu' olmalı")
    for i, b in enumerate(s, 1):
        sec = re.findall(r"^([A-E])\) ", b, flags=re.M)
        c = re.search(r"\*\*Cevap:\*\*\s*([A-E])\s*$", b, flags=re.M)
        if sec != list("ABCDE"): hata.append(f"{ad} soru {i}: seçenekler A–E değil ({''.join(sec)})")
        if not c: hata.append(f"{ad} soru {i}: **Cevap:** yok")
        else: harf[c.group(1)] += 1
        if "**Çözüm:**" not in b: hata.append(f"{ad} soru {i}: **Çözüm:** yok")
        sira_denetle(ad, i, b)
    if m.count("$") % 2: hata.append(f"{ad}: eşleşmeyen $ işareti")
    gorselleri_denetle(ad, m)
    if len(s) >= 20 and harf and max(harf.values()) > 0.3 * len(s) + 1: hata.append(f"{ad}: cevap harfleri dengesiz {dict(harf)}")
# Görsel atıfları: ATIF.md'deki her satırın dosyası var, indirilen her resmin satırı var (birleştirilmiş resimde birden çok satır olabilir)
atif = set(re.findall(r"^\| `([^`]+)` \|", (K / "gorsel/ATIF.md").read_text(encoding="utf8"), flags=re.M))
for g in sorted(atif):
    if not (K / g).exists(): hata.append(f"ATIF.md: dosya yok ({g}); satırı 'tools/gorsel.py sil {g}' ile kaldır")
for g in sorted(K.glob("gorsel/*/*")):
    if g.suffix.lower() in (".jpg", ".jpeg", ".png", ".gif", ".webp") and str(g.relative_to(K)) not in atif:
        hata.append(f"{g.relative_to(K)}: ATIF.md'de atıf satırı yok (resimler yalnızca 'tools/gorsel.py indir' ile alınır)")
print("Cevap dağılımı:", dict(sorted(sayac.items())))
if sayac and max(sayac.values()) > 0.3 * sum(sayac.values()) + 2:
    hata.append("Cevap harfleri dengesiz dağılmış")
print("\n".join(hata) or "Biçim denetimi: sorun yok")
sys.exit(1 if hata else 0)
