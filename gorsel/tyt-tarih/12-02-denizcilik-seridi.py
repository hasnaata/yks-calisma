import sys; sys.path.insert(0, "tools")
from cizim import *

# Avrupa'nın okyanus şirketleri (üstte) ve Osmanlı denizciliği (altta); yıllar gerçek aralıklarla
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(1585, 1790); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.plot([1590, 1785], [0, 0], color=CIZGI, lw=3, solid_capstyle="round")
for y in (1600, 1650, 1700, 1750):
    ax.text(y, -0.12, str(y), ha="center", va="top", fontsize=9, color=SOLUK)
olaylar = [(1601, "İngiliz ve\nHollanda\nşirketleri", 1, MAVI, "1600–1602"),
           (1664, "Fransız\nşirketi", 1, MAVI, "1664"),
           (1654, "Venedik\nÇanakkale'yi\nabluka eder", -1, KIRMIZI, "1654"),
           (1770, "Çeşme\nBaskını", -1, KIRMIZI, "1770"),
           (1773, "Tersane\nHendesehanesi", 1, YESIL, "1773")]
for yil, ad, yon, renk, etiket in olaylar:
    ax.plot([yil, yil], [0, 0.9 * yon], color=renk, lw=1.2)
    ax.plot(yil, 0, "o", color=renk, markersize=7, markeredgecolor="white")
    va = "bottom" if yon > 0 else "top"
    ax.text(yil, 0.95 * yon, etiket, ha="center", va=va, fontsize=11, fontweight="bold", color=renk)
    ax.text(yil, 1.45 * yon, ad, ha="center", va=va, fontsize=10, color=YAZI)
kaydet(fig, __file__)
