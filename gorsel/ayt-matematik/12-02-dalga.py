import sys; sys.path.insert(0, "tools")
from cizim import *

# y = √3 sin x + cos x = 2 sin(x + π/6) ve y = 1 doğrusu, 0 ≤ x < 2π
fig, ax = sekil(6.4, 3.6)
eksenler(ax, x=(-0.3, 7.0), y=(-2.6, 2.8), izgara=False)
xs = np.linspace(0, 2 * np.pi, 400)
ax.plot(xs, np.sqrt(3) * np.sin(xs) + np.cos(xs), color=MAVI)
ax.hlines([2, -2], 0, 2 * np.pi, colors=SOLUK, linestyles="--", lw=1.2)
ax.hlines(1, -0.2, 6.6, colors=SARI, lw=2)
ax.text(6.65, 1, "y = 1", color=SARI, va="center", fontsize=12)
nokta(ax, 0, 1, renk=KIRMIZI); nokta(ax, 2 * np.pi / 3, 1, renk=KIRMIZI)
nokta(ax, 2 * np.pi, 1, renk=MAVI, dolu=False)
ax.set_xticks([2 * np.pi / 3, np.pi, 3 * np.pi / 2, 2 * np.pi])
ax.set_xticklabels(["2π/3", "π", "3π/2", "2π"])
ax.set_yticks([-2, 2]); ax.set_yticklabels(["−2", "2"])
ax.text(3.9, 2.25, "y = √3 sin x + cos x", color=MAVI, fontsize=12)
kaydet(fig, __file__)
