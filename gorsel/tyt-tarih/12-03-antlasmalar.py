import sys; sys.path.insert(0, "tools")
from cizim import *

# 18. yüzyıl antlaşmaları: yeşil Osmanlı lehine, kırmızı aleyhine (yıllar gerçek aralıklarla)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(1690, 1802); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.plot([1695, 1797], [0, 0], color=CIZGI, lw=3, solid_capstyle="round")
olaylar = [(1699, "Karlofça", 1, KIRMIZI), (1711, "Prut", -1, YESIL), (1718, "Pasarofça", 1, KIRMIZI),
           (1739, "Belgrad", -1, YESIL), (1774, "Küçük\nKaynarca", 1, KIRMIZI), (1792, "Yaş", -1, KIRMIZI)]
for yil, ad, yon, renk in olaylar:
    ax.plot([yil, yil], [0, 0.9 * yon], color=renk, lw=1.2)
    ax.plot(yil, 0, "o", color=renk, markersize=7, markeredgecolor="white")
    va = "bottom" if yon > 0 else "top"
    ax.text(yil, 0.95 * yon, str(yil), ha="center", va=va, fontsize=11, fontweight="bold", color=renk)
    ax.text(yil, 1.45 * yon, ad, ha="center", va=va, fontsize=10, color=YAZI)
kaydet(fig, __file__)
