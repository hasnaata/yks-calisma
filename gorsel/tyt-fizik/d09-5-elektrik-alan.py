import sys; sys.path.insert(0, "tools")
from cizim import *

# +q yükü O'da; K sağda d, L yukarıda 2d, M solda 2d uzaklıkta (1 kare = d).
fig, ax = sekil(4.4, 4.0); ax.set_aspect("equal"); ax.axis("off")
for x in range(-3, 4): ax.plot([x, x], [-1, 3], color=CIZGI, lw=0.8, zorder=0)
for y in range(-1, 4): ax.plot([-3, 3], [y, y], color=CIZGI, lw=0.8, zorder=0)
ax.add_patch(patches.Circle((0, 0), 0.28, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.6, zorder=5))
ax.text(0, 0, "+q", ha="center", va="center", fontsize=10, color=KIRMIZI, zorder=6)
ax.text(0.15, -0.5, "O", ha="left", va="center", fontsize=12)
nokta(ax, 1, 0); ax.text(1.12, -0.38, "K", fontsize=13)
nokta(ax, 0, 2); ax.text(0.15, 2.18, "L", fontsize=13)
nokta(ax, -2, 0); ax.text(-1.95, -0.42, "M", fontsize=13)
ax.text(3.2, 3.0, "1 kare = d", ha="right", va="bottom", fontsize=10, color=SOLUK)
ax.set_xlim(-3.3, 3.3); ax.set_ylim(-1.3, 3.5)
kaydet(fig, __file__)
