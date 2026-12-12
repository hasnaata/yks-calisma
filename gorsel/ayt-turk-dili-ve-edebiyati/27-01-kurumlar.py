import sys; sys.path.insert(0, "tools")
from cizim import *

# Cumhuriyet tiyatrosunun kurumları: ölçekli zaman şeridi (yıllar gerçek aralıklarla)
fig, ax = sekil(6.5, 3.0)
ax.set_xlim(1908, 1956); ax.set_ylim(-2.6, 2.4); ax.axis("off")
ax.add_patch(patches.Rectangle((1923, -0.12), 1950 - 1923, 0.24, color=MAVI, lw=0))
ax.plot([1910, 1923], [0, 0], color=CIZGI, lw=3)
ax.text(1942, -0.35, "1923–1950", ha="center", va="top", fontsize=10, color=MAVI)
olaylar = [(1914, "Darülbedayi\nkurulur", -1), (1934, "Şehir Tiyatroları\nadını alır", -1),
           (1935, "ilk çocuk\noyunu", 1), (1949, "Devlet Tiyatroları\nkurulur", 1)]
for yil, ad, yon in olaylar:
    uc = 0.95 * yon
    ax.plot([yil, yil], [0, uc], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    if yon < 0:
        ax.text(yil, uc - 0.05, str(yil), ha="center", va="top", fontsize=12, fontweight="bold")
        ax.text(yil, uc - 0.5, ad, ha="center", va="top", fontsize=9.5, color=SOLUK)
    else:
        ax.text(yil, uc + 0.05, str(yil), ha="center", va="bottom", fontsize=12, fontweight="bold")
        ax.text(yil, uc + 0.5, ad, ha="center", va="bottom", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
