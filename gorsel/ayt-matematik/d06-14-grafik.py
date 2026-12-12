import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 14: f(x) = 1 - 2 sin 2x, [0, 2π] aralığında.
xs = np.linspace(0, 2 * np.pi, 600); ys = 1 - 2 * np.sin(2 * xs)
fig, ax = sekil(6.2, 3.6)
eksenler(ax, x=(-0.4, 2 * np.pi + 0.5), y=(-1.8, 3.8), izgara=False)
ax.plot(xs, ys, color=MAVI)
ticks = [np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi, 3 * np.pi / 2, 2 * np.pi]
ax.set_xticks(ticks); ax.set_xticklabels(["π/4", "π/2", "3π/4", "π", "3π/2", "2π"])
ax.set_yticks([-1, 1, 3]); ax.set_yticklabels(["−1", "1", "3"])
for xv, yv in [(np.pi / 4, -1), (3 * np.pi / 4, 3)]:
    ax.plot([xv, xv], [0, yv], ls="--", color=SOLUK, lw=1)
    ax.plot([0, xv], [yv, yv], ls="--", color=SOLUK, lw=1)
    nokta(ax, xv, yv, renk=MAVI)
nokta(ax, 0, 1, renk=MAVI)
ax.text(2 * np.pi + 0.1, 1.25, "y = f(x)", color=MAVI, fontsize=12, ha="left")
kaydet(fig, __file__)
