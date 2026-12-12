import sys; sys.path.insert(0, "tools")
from cizim import *

# y = 1 − cos x, −π ≤ x ≤ 2π
fig, ax = sekil(5.8, 3.0)
eksenler(ax, x=(-np.pi - 0.4, 2 * np.pi + 0.8), y=(-0.7, 2.6))
ticks = [-np.pi, -np.pi / 2, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi]
ax.set_xticks(ticks); ax.set_xticklabels(["−π", "−π/2", "π/2", "π", "3π/2", "2π"], fontsize=10)
ax.set_yticks([1, 2]); ax.set_yticklabels(["1", "2"], fontsize=10)
xs = np.linspace(-np.pi, 2 * np.pi, 600)
ax.plot(xs, 1 - np.cos(xs), color=MAVI)
kaydet(fig, __file__)
