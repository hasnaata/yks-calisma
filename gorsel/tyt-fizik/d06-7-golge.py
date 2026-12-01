import sys; sys.path.insert(0, "tools")
from cizim import *

# K (0,2), L (0,-2) noktasal kaynaklar; cisim x=3'te -1..1; perde x=6.
fig, ax = sekil(4.6, 4.6); ax.set_aspect("equal"); ax.axis("off")
for x in range(0, 7): ax.plot([x, x], [-5, 5], color=CIZGI, lw=0.8, zorder=0)
for y in range(-5, 6): ax.plot([0, 6], [y, y], color=CIZGI, lw=0.8, zorder=0)
nokta(ax, 0, 2, ""); nokta(ax, 0, -2, "")
ax.text(-0.35, 2, "K", ha="right", va="center", fontsize=13)
ax.text(-0.35, -2, "L", ha="right", va="center", fontsize=13)
ax.plot([3, 3], [-1, 1], color=YAZI, lw=5, solid_capstyle="butt")
ax.text(3.25, 1.25, "Cisim", fontsize=11, va="bottom")
ax.plot([6, 6], [-5, 5], color=SOLUK, lw=4)
ax.text(6.25, 4.5, "Perde", fontsize=11, va="center")
ax.set_xlim(-1.0, 7.6); ax.set_ylim(-5.3, 5.3)
kaydet(fig, __file__)
