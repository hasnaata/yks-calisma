import sys; sys.path.insert(0, "tools")
from cizim import *

# Osmanlı'da modern okullar zaman şeridi (ölçekli)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(1722, 1872); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.add_patch(patches.Rectangle((1734, -0.12), 1859 - 1734, 0.24, color=CIZGI, lw=0))
okullar = [(1734, "Hendesehane", 1, "center", MAVI), (1775, "Mühendishane-i\nBahr-i Hümâyun", -1, "center", MAVI),
           (1795, "Mühendishane-i\nBerr-i Hümâyun", 1, "center", MAVI), (1827, "Mekteb-i\nTıbbiye", -1, "right", MAVI),
           (1834, "Mekteb-i\nHarbiye", 1, "center", MAVI), (1859, "Mekteb-i\nMülkiye", -1, "center", YESIL)]
for yil, ad, yon, ha, renk in okullar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=8, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha=ha, va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
