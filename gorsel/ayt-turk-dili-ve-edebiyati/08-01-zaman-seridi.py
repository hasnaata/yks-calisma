import sys; sys.path.insert(0, "tools")
from cizim import *

# Tanzimat edebiyatı zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 2.0)
ax.set_xlim(1832, 1903); ax.set_ylim(-2.5, 0.9); ax.axis("off")
ax.add_patch(patches.Rectangle((1839, -0.06), 1860 - 1839, 0.12, color=CIZGI, lw=0))
ax.add_patch(patches.Rectangle((1860, -0.12), 1876 - 1860, 0.24, color=MAVI, lw=0))
ax.add_patch(patches.Rectangle((1876, -0.12), 1896 - 1876, 0.24, color=SARI, lw=0))
ax.text(1868, 0.35, "Birinci Dönem", ha="center", va="bottom", fontsize=10, color=MAVI)
ax.text(1886, 0.35, "İkinci Dönem", ha="center", va="bottom", fontsize=10, color=SARI)
olaylar = [(1839, "Tanzimat\nFermanı", -1), (1860, "Tercüman-ı\nAhvâl", -1),
           (1876, "dönem\nayrımı", -1), (1896, "Servetifünun\nbaşlar", -1)]
for yil, ad, yon in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha="center", va="top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
