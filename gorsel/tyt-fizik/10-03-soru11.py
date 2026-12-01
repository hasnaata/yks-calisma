import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: R aynası y = 0 (x 0..8), P aynası x = 6 (y 3..8). Işın S(1,4) -> (3,0) -> (6,6) -> (5,8) = N.
fig, ax = sekil(4.8, 4.8)
ax.set_aspect("equal"); ax.axis("off")
for x in range(0, 9): ax.plot([x, x], [0, 8], color=CIZGI, lw=0.6)
for y in range(0, 9): ax.plot([0, 8], [y, y], color=CIZGI, lw=0.6)
ax.plot([0, 8], [0, 0], color=MAVI, lw=4, zorder=4); ax.plot([6, 6], [3, 8], color=MAVI, lw=4, zorder=4)
for x in np.arange(0.1, 8, 0.4): ax.plot([x, x + 0.2], [-0.03, -0.25], color=MAVI, lw=1)
for y in np.arange(3.1, 8, 0.4): ax.plot([6.03, 6.25], [y, y + 0.2], color=MAVI, lw=1)
ax.text(8, -0.35, "R aynası", ha="right", va="top", fontsize=11, color=MAVI)
ax.text(6.35, 3.0, "P aynası", ha="left", va="bottom", fontsize=11, color=MAVI, rotation=90)
ax.plot(1, 4, "o", color=SARI, markersize=10, zorder=5); ax.text(0.75, 4.1, "S", ha="right", va="bottom", fontsize=13)
ax.annotate("", xy=(3, 0), xytext=(1, 4), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=15), zorder=5)
for (x, ad) in ((2, "K"), (3, "L"), (4, "M"), (5, "N"), (7, "P")):
    nokta(ax, x, 8, ""); ax.text(x, 8.25, ad, ha="center", va="bottom", fontsize=13)
ax.set_xlim(-0.5, 8.6); ax.set_ylim(-0.9, 9.0)
kaydet(fig, __file__)
