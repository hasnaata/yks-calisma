import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 12: ayna y = 0, x 2..5; göz G(1, 2). Görülenler: L(4,2), M(6,1). Görülmeyenler: K(2,3), N(8,1), P(3,4).
fig, ax = sekil(5.6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
for x in range(0, 10): ax.plot([x, x], [0, 5], color=CIZGI, lw=0.6)
for y in range(0, 6): ax.plot([0, 9], [y, y], color=CIZGI, lw=0.6)
ax.plot([2, 5], [0, 0], color=MAVI, lw=5, zorder=4)
for x in np.arange(2.05, 5, 0.3): ax.plot([x, x + 0.15], [-0.04, -0.22], color=MAVI, lw=1)
ax.text(3.5, -0.3, "ayna", ha="center", va="top", fontsize=11, color=MAVI)
ax.plot(1, 2, "o", color=YAZI, markersize=9, zorder=5); ax.text(0.8, 2.15, "G", ha="right", va="bottom", fontsize=13)
for (x, y, ad) in ((2, 3, "K"), (4, 2, "L"), (6, 1, "M"), (8, 1, "N"), (3, 4, "P")):
    nokta(ax, x, y, ""); ax.text(x + 0.15, y + 0.15, ad, ha="left", va="bottom", fontsize=13)
ax.set_xlim(-0.3, 9.3); ax.set_ylim(-0.8, 5.3)
kaydet(fig, __file__)
