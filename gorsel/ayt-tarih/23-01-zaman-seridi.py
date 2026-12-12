import sys; sys.path.insert(0, "tools")
from cizim import *

# II. Dünya Savaşı zaman şeridi (ölçekli: yıllar gerçek aralıklarla)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(1938.3, 1946.0); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.add_patch(patches.Rectangle((1939.67, -0.12), 1942.9 - 1939.67, 0.24, color=KIRMIZI, lw=0))
ax.add_patch(patches.Rectangle((1942.9, -0.12), 1945.6 - 1942.9, 0.24, color=YESIL, lw=0))
ax.text(1940.55, -0.3, "Mihver ilerliyor", ha="center", va="top", fontsize=10, color=KIRMIZI)
ax.text(1944.25, 0.3, "Müttefikler ilerliyor", ha="center", va="bottom", fontsize=10, color=YESIL)
olaylar = [(1939.67, "1939", "Polonya'nın\nişgali", 1), (1941.47, "1941", "Barbarossa", 1),
           (1941.93, "1941", "Pearl\nHarbor", -1), (1942.9, "1942-43", "Stalingrad", 1),
           (1944.43, "1944", "Normandiya\nÇıkarması", -1), (1945.6, "1945", "Atom\nbombaları", 1)]
for x, yil, ad, yon in olaylar:
    ax.plot([x, x], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(x, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(x, y, yil, ha="center", va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(x, y + 0.45 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
