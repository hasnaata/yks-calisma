import sys; sys.path.insert(0, "tools")
from cizim import *

# Kareli zemin. K(0,0), L(2,0) aynı doğru üzerinde; cisim x=4, y -1..1; perde x=8, y -4..4.
fig, ax = sekil(5.6, 4.0)
ax.set_aspect("equal"); ax.axis("off")
for x in range(-1, 10): ax.plot([x, x], [-4, 4], color=CIZGI, lw=0.7, zorder=0)
for y in range(-4, 5): ax.plot([-1, 9], [y, y], color=CIZGI, lw=0.7, zorder=0)
ax.plot([4, 4], [-1, 1], color=YAZI, lw=7, solid_capstyle="butt", zorder=3)
ax.plot([8, 8], [-4, 4], color=SOLUK, lw=3.5, zorder=3)
for x, ad in ((0, "K"), (2, "L")):
    ax.plot(x, 0, "o", color="#f2b600", markersize=12, markeredgecolor=SARI, markeredgewidth=1.5, zorder=5)
    ax.text(x, -0.4, ad, ha="center", va="top", fontsize=14, fontweight="bold", bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(4, 1.25, "cisim", ha="center", va="bottom", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(8, 4.2, "perde", ha="center", va="bottom", fontsize=12)
ax.set_xlim(-1.2, 9.2); ax.set_ylim(-4.3, 4.9)
kaydet(fig, __file__)
