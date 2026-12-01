import sys; sys.path.insert(0, "tools")
from cizim import *

# K(0,1), L(0,-1); cisim x=2, -1..1; perde x=4. K'nin gölgesi [-3,1], L'nin gölgesi [-1,3].
fig, ax = sekil(6.2, 4.4)
ax.set_aspect("equal"); ax.axis("off")
KOYU, ORTA = "#3a3a3a", "#b5b5b5"
ax.add_patch(patches.Polygon([(2, 1), (4, 1), (4, 3)], facecolor=ORTA, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([(2, -1), (4, -1), (4, -3)], facecolor=ORTA, edgecolor="none", zorder=0))
ax.add_patch(patches.Rectangle((2, -1), 2, 2, facecolor=KOYU, edgecolor="none", zorder=0))
K, L = (0, 1), (0, -1)
for (x0, y0), renk in ((K, MAVI), (L, KIRMIZI)):
    for kenar in ((2, 1), (2, -1)):
        m = (kenar[1] - y0) / (kenar[0] - x0)
        ax.plot([x0, 4], [y0, y0 + m * 4], color=renk, lw=1.5, zorder=2)
ax.plot([2, 2], [-1, 1], color=YAZI, lw=6, solid_capstyle="butt", zorder=3)
ax.plot([4, 4], [-4.2, 4.2], color=SOLUK, lw=3, zorder=3)
ax.plot([4, 4], [-1, 1], color="#1a1a1a", lw=8, solid_capstyle="butt", zorder=4)
for a, b in ((1, 3), (-3, -1)):
    ax.plot([4, 4], [a, b], color="#8c8c8c", lw=8, solid_capstyle="butt", zorder=4)
for (x, y), ad, renk in ((K, "K", MAVI), (L, "L", KIRMIZI)):
    ax.plot(x, y, "o", color="#f2b600", markersize=12, markeredgecolor=renk, markeredgewidth=2, zorder=5)
    ax.text(x - 0.3, y, ad, ha="right", va="center", fontsize=14, color=renk, fontweight="bold")
ax.text(1.9, 1.3, "cisim", ha="right", va="bottom", fontsize=12)
ax.text(4, 4.35, "perde", ha="center", va="bottom", fontsize=12)
for y, yazi in ((3.6, "aydınlık"), (2, "yarı gölge"), (0, "tam gölge"), (-2, "yarı gölge"), (-3.6, "aydınlık")):
    ax.text(4.3, y, yazi, ha="left", va="center", fontsize=12)
ax.set_xlim(-0.8, 6.6); ax.set_ylim(-4.4, 4.9)
kaydet(fig, __file__)
