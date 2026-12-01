import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6, 1.8)
ax.axis("off"); ax.set_aspect("equal")
ax.plot([-0.4, 6.4], [0, 0], color=SOLUK, lw=1.2, zorder=1)
for x, ad, yuk in ((0, "K", "+q"), (6, "L", "+4q")):
    ax.add_patch(patches.Circle((x, 0), 0.25, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=2, zorder=3))
    ax.text(x, 0.42, ad, ha="center", va="bottom", fontsize=13, fontweight="bold")
    ax.text(x, -0.42, yuk, ha="center", va="top", fontsize=12.5, color=KIRMIZI)
for i in range(1, 6):
    ax.plot([i, i], [-0.1, 0.1], color=YAZI, lw=1.4)
    ax.text(i, 0.25, str(i), ha="center", va="bottom", fontsize=12.5)
ax.text(3, -0.45, "Bütün aralıklar eşittir.", ha="center", va="top", fontsize=11, color=SOLUK)
ax.set_xlim(-0.6, 6.6); ax.set_ylim(-1.0, 0.9)
kaydet(fig, __file__)
