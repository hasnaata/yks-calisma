import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye nüfusunun yapısı: yaş grupları (2023), çalışanların sektörleri (2022), kent-kır (2023). Yüzde.
satirlar = [
    ("Yaş grupları (2023)", [("0-14", 21.4, SARI_ACIK, SARI), ("15-64", 68.3, MAVI_ACIK, MAVI), ("65+", 10.2, KIRMIZI_ACIK, KIRMIZI)]),
    ("Çalışanlar (2022)", [("Tarım", 15.8, YESIL_ACIK, YESIL), ("Sanayi", 27.7, SARI_ACIK, SARI), ("Hizmet", 56.5, MAVI_ACIK, MAVI)]),
    ("Yerleşme (2023)", [("Kent", 93.0, MAVI_ACIK, MAVI), ("Kır", 7.0, YESIL_ACIK, YESIL)]),
]
fig, ax = sekil(6.4, 3.2)
for i, (baslik, parcalar) in enumerate(satirlar):
    y = (2 - i) * 1.35; x = 0
    ax.text(0, y + 0.38, baslik, fontsize=12, color=YAZI, va="bottom")
    for ad, deger, dolgu, kenar in parcalar:
        ax.barh(y, deger, left=x, height=0.62, color=dolgu, edgecolor=kenar, lw=1.2)
        d = f"%{deger:g}".replace('.', ',')
        yazi_ = f"{ad}\n{d}" if deger > 12 else d
        ax.text(x + deger / 2, y, yazi_, ha="center", va="center", fontsize=10.5 if deger > 12 else 9.5, color=kenar)
        x += deger
ax.text(100.5, 0, "Kır", ha="left", va="center", fontsize=10.5, color=YESIL)
ax.text(100.5, 2.7, "65+", ha="left", va="center", fontsize=10.5, color=KIRMIZI)
ax.set_xlim(0, 108); ax.set_ylim(-0.35, 3.25); ax.axis("off")
kaydet(fig, __file__)
