import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 2 cos(x/2) + 3, 0 ≤ x ≤ 4π
fig, ax = sekil(6.0, 3.2)
eksenler(ax, x=(-0.5, 4 * np.pi + 0.9), y=(-0.6, 6.0))
ticks = [np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi]
ax.set_xticks(ticks); ax.set_xticklabels(["π", "2π", "3π", "4π"], fontsize=10)
ax.set_yticks([1, 3, 5]); ax.set_yticklabels(["1", "3", "5"], fontsize=10)
xs = np.linspace(0, 4 * np.pi, 600)
ax.plot(xs, 2 * np.cos(xs / 2) + 3, color=MAVI)
ax.plot([0, 2 * np.pi], [1, 1], color=SOLUK, lw=1, ls="--"); ax.plot([2 * np.pi, 2 * np.pi], [0, 1], color=SOLUK, lw=1, ls="--")
ax.plot([0, 4 * np.pi], [5, 5], color=SOLUK, lw=1, ls="--")
ax.text(4 * np.pi + 0.2, 4.2, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
