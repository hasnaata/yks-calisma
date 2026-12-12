import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x², tanım kümesi [−1, 3]. f(−1) = 1, f(0) = 0 (minimum), f(3) = 9 (maksimum, uç noktada).
fig, ax = sekil(4.6, 4.4)
eksenler(ax, x=(-2.2, 4.2), y=(-1.2, 10.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-2, 3.6, 200); ax.plot(xs, xs ** 2, color=CIZGI, lw=1.6, ls="--")
xs = np.linspace(-1, 3, 200); ax.plot(xs, xs ** 2, color=MAVI, lw=2.6)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for x0, y0 in ((-1, 1), (3, 9)):
    ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2); ax.plot([0, x0], [y0, y0], ":", color=SOLUK, lw=1.2)
nokta(ax, -1, 1, renk=YAZI); nokta(ax, 3, 9, renk=YESIL); nokta(ax, 0, 0, renk=SARI)
ax.text(-1, -0.35, "−1", ha="center", va="top", fontsize=13, bbox=kutu)
ax.text(3, -0.35, "3", ha="center", va="top", fontsize=13, bbox=kutu)
ax.text(-0.15, 9, "9", ha="right", va="center", fontsize=13, bbox=kutu)
ax.text(0.15, 1.15, "1", ha="left", va="bottom", fontsize=13, bbox=kutu)
ax.text(2.85, 9.6, "maksimum (uç nokta)", ha="right", color=YESIL, fontsize=12, fontweight="bold")
ax.text(0.35, -0.9, "minimum", ha="left", color=SARI, fontsize=12, fontweight="bold")
ax.text(1.95, 2.3, "y = x²", color=MAVI, fontsize=13)
kaydet(fig, __file__)
