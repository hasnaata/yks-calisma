#!/usr/bin/env python3
"""Bir dersin bütün sorularını (dersteki "Kendini dene" soruları + alıştırma) ya da bir denemeyi cevap ve çözümleri silinmiş olarak yazdırır (kör çözüm denetimi için).
Kullanım: python3 tools/kor.py <yol>            (yol: mufredat.json'daki 'yol' ya da denemeler/<ders-id>/NN, uzantısız)
          python3 tools/kor.py <yol> --anahtar  yalnızca cevap anahtarını tek satırda yazdırır (kör çözümden SONRA karşılaştırmak için)
          python3 tools/kor.py <yol> --ders     dersin metnini "Kendini dene" cevapları ve çözümleri silinmiş olarak yazdırır
                                                (kör çözerken derse bakmak gerekirse; ders dosyasını açmak ya da içinde aramak cevapları gösterir)
Derste "Kendini dene" soruları K1, K2, K3 adıyla alıştırmadan önce gelir; anahtar satırı: K1:B K2:D K3:A 1:C 2:A ...  Denemede: 1:C 2:A ..."""
import re, sys, pathlib
K = pathlib.Path(__file__).resolve().parent.parent
def harfler(s): return re.findall(r"^\*\*Cevap:\*\*\s*([A-E])", s, flags=re.M)
def kor(s): return re.sub(r"\*\*Cevap:\*\*.*?(?=^#{2,3} |\Z)", "\n", s, flags=re.S | re.M)
yol, anahtar = sys.argv[1], "--anahtar" in sys.argv[2:]
alistirma = K / (yol + ".alistirma.md")
if alistirma.exists():   # ders: önce dersteki "Kendini dene" soruları (K1, K2, K3), sonra alıştırma
    ders = K / (yol + ".md")
    if "--ders" in sys.argv[2:]: print(kor(ders.read_text(encoding="utf8"))); sys.exit()
    m = re.search(r"^## Kendini dene[^\n]*\n(.*?)(?=^## |\Z)", ders.read_text(encoding="utf8") if ders.exists() else "", flags=re.S | re.M)
    dene, s = m.group(1) if m else "", alistirma.read_text(encoding="utf8")
    if anahtar:
        print(" ".join([f"K{i}:{c}" for i, c in enumerate(harfler(dene), 1)] + [f"{i}:{c}" for i, c in enumerate(harfler(s), 1)])); sys.exit()
    on, govde = (s.split("---\n", 2)[1], s.split("---\n", 2)[2]) if s.startswith("---\n") else ("", s)
    print(f"---\n{on}---\n" if on else "", end="")
    if dene: print("## Kendini dene (dersin içindeki sorular; cevap satırında K1, K2, K3)\n\n" + kor(re.sub(r"^### Soru (\d+)[^\n]*", r"### K\1", dene, flags=re.M)).rstrip() + "\n")
    print(kor(govde))
else:                    # deneme dosyası: denemeler/<ders-id>/NN
    s = (K / (yol + ".md")).read_text(encoding="utf8")
    if anahtar: print(" ".join(f"{i}:{c}" for i, c in enumerate(harfler(s), 1))); sys.exit()
    print(kor(re.sub(r"^(### Soru \d+)[^\n]*", r"\1", s, flags=re.M)))   # konu etiketi ipucu vermesin
