import sys; sys.path.insert(0, "tools")
from cizim import *

# Kapitülasyonların gelişimi: zaman şeridi (ölçekli)
fig, ax = sekil(6.4, 2.4)
ax.set_xlim(1505, 1868); ax.set_ylim(-1.2, 2.5); ax.axis("off")
ax.add_patch(patches.Rectangle((1535, -0.1), 1740 - 1535, 0.2, color=SARI, lw=0))
ax.add_patch(patches.Rectangle((1740, -0.1), 1838 - 1740, 0.2, color=KIRMIZI, lw=0))
ax.text(1637, -0.35, "padişah değişince yenilenir", ha="center", va="top", fontsize=10, color=SARI)
olaylar = [(1535, "Fransa'ya\nayrıcalık", 1), (1740, "Sürekli\nhâle gelir", 1), (1838, "Balta Limanı\n(İngiltere)", 1)]
for yil, ad, yon in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    ax.text(yil, 1.0, str(yil), ha="center", va="bottom", fontsize=12, fontweight="bold")
    ax.text(yil, 1.45, ad, ha="center", va="bottom", fontsize=10, color=SOLUK)
ax.text(1789, -0.35, "yenilenmez", ha="center", va="top", fontsize=10, color=KIRMIZI)
kaydet(fig, __file__)
