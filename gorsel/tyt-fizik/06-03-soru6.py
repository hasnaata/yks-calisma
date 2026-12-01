import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6, 2.0)
ax.axis("off"); ax.set_aspect("equal")
ax.plot([-0.3, 3.3], [0, 0], color=CIZGI, lw=1.2, zorder=1)
for x, ad, yuk, renk, acik in ((0, "K", "+q", KIRMIZI, KIRMIZI_ACIK), (1, "L", "+q", KIRMIZI, KIRMIZI_ACIK), (3, "M", "−4q", MAVI, MAVI_ACIK)):
    ax.add_patch(patches.Circle((x, 0), 0.2, facecolor=acik, edgecolor=renk, lw=2, zorder=3))
    ax.text(x, 0.36, ad, ha="center", va="bottom", fontsize=13, fontweight="bold")
    ax.text(x, -0.34, yuk, ha="center", va="top", fontsize=12.5, color=renk)
for a, b, et in ((0, 1, "d"), (1, 3, "2d")):
    ax.annotate("", xy=(b, -0.95), xytext=(a, -0.95), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.1))
    ax.text((a + b) / 2, -1.02, et, ha="center", va="top", fontsize=12, color=SOLUK)
ax.set_xlim(-0.5, 3.5); ax.set_ylim(-1.5, 0.8)
kaydet(fig, __file__)
