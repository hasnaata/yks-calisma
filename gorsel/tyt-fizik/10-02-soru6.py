import sys; sys.path.insert(0, "tools")
from cizim import *

# Kareli zemin. K(0,4), L(0,-4); cisim x=4, y -2..2; perde x=6, y -6..6. (Işınlar çizilmez.)
fig, ax = sekil(4.6, 6.0)
ax.set_aspect("equal"); ax.axis("off")
for x in range(-1, 8): ax.plot([x, x], [-6, 6], color=CIZGI, lw=0.7, zorder=0)
for y in range(-6, 7): ax.plot([-1, 7], [y, y], color=CIZGI, lw=0.7, zorder=0)
ax.plot([4, 4], [-2, 2], color=YAZI, lw=7, solid_capstyle="butt", zorder=3)
ax.plot([6, 6], [-6, 6], color=SOLUK, lw=3.5, zorder=3)
for (x, y), ad in (((0, 4), "K"), ((0, -4), "L")):
    ax.plot(x, y, "o", color="#f2b600", markersize=12, markeredgecolor=SARI, markeredgewidth=1.5, zorder=5)
    ax.text(x - 0.35, y, ad, ha="right", va="center", fontsize=14, fontweight="bold")
ax.text(4, 2.25, "cisim", ha="center", va="bottom", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(6, 6.2, "perde", ha="center", va="bottom", fontsize=12)
ax.set_xlim(-1.6, 7.2); ax.set_ylim(-6.3, 6.9)
kaydet(fig, __file__)
