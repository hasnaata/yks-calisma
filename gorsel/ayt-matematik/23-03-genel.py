import sys; sys.path.insert(0, "tools")
from cizim import *

# x² + y² + 6x − 8y = 0: M(−3, 4), r = 5, F = 0 olduğu için orijinden geçer.
fig, ax = sekil(5.4, 5.0)
eksenler(ax, x=(-9.0, 3.2), y=(-1.9, 10.0))
ax.set_aspect("equal")
ax.set_xticks([])
ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(-3 + 5 * np.cos(t), 4 + 5 * np.sin(t), color=MAVI)
ax.plot([-3, -3], [0, 4], color=SOLUK, lw=1, ls="--"); ax.plot([-3, 0], [4, 4], color=SOLUK, lw=1, ls="--")
ax.plot([-3, 0], [4, 0], color=KIRMIZI, lw=2.4)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
nokta(ax, -3, 4, "M(−3, 4)", dx=-2.6, dy=0.35, renk=MAVI)
nokta(ax, 0, 0, "O", dx=0.25, dy=-0.85, renk=KIRMIZI)
ax.text(-1.05, 2.1, "r = 5", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(-8.7, -1.5, "x² + y² + 6x − 8y = 0", color=MAVI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
