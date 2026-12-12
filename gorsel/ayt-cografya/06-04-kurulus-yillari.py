import sys; sys.path.insert(0, "tools")
from cizim import *

# Örgütlerin kuruluş yılları (MEBİ konu özeti). Türkiye kurucu ya da öncü üye ise yeşil.
olaylar = [
    (1945, "BM", YESIL), (1949, "NATO", MAVI), (1951, "AKÇT (AB'nin temeli)", MAVI),
    (1960, "OPEC", MAVI), (1961, "OECD", YESIL), (1969, "İİT", MAVI),
    (1991, "BDT", MAVI), (1992, "KEİ", YESIL), (1997, "D-8", YESIL), (1999, "G-20", MAVI),
]
fig, ax = sekil(6.2, 4.6)
ax.axis("off")
ax.set_xlim(-1, 10); ax.set_ylim(2035, 1937)
ax.plot([0, 0], [1940, 2004], color=SOLUK, lw=1.4)
for yil, ad, renk in olaylar:
    ax.plot(0, yil, "o", color=renk, markersize=7, zorder=3)
for i, (yil, ad, renk) in enumerate(olaylar):
    y = 1941 + i * 9.2
    ax.plot([0.15, 1.6], [yil, y], color=CIZGI, lw=0.9)
    ax.text(1.75, y, f"{yil}  {ad}", va="center", fontsize=12, color=renk)
ax.text(-0.3, 1940, "1940", ha="right", va="center", fontsize=10, color=SOLUK)
ax.text(-0.3, 2004, "2000", ha="right", va="center", fontsize=10, color=SOLUK)
ax.text(1.75, 2032, "Yeşil: Türkiye kurucu ya da öncü üye", fontsize=11, color=YESIL, va="center")
kaydet(fig, __file__)
