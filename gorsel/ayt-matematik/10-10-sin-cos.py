import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.4, 3.3)
eksenler(ax, x=(-2 * np.pi - 0.4, 2 * np.pi + 0.8), y=(-1.75, 1.85))
ticks = [-2 * np.pi, -3 * np.pi / 2, -np.pi, -np.pi / 2, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi]
ads = ["−2π", "−3π/2", "−π", "−π/2", "π/2", "π", "3π/2", "2π"]
ax.set_xticks(ticks); ax.set_xticklabels([])
for t, ad in zip(ticks, ads):
    ax.text(t, -1.15, ad, ha="center", va="top", color=SOLUK, fontsize=10)
ax.set_yticks([-1, 1]); ax.set_yticklabels(["−1", "1"], fontsize=10)
xs = np.linspace(-2 * np.pi, 2 * np.pi, 800)
ax.plot(xs, np.sin(xs), color=MAVI)
ax.plot(xs, np.cos(xs), color=YESIL)
ax.text(np.pi / 2, 1.25, "y = sin x", ha="center", color=MAVI, fontsize=11)
ax.text(-2 * np.pi, 1.25, "y = cos x", ha="center", color=YESIL, fontsize=11)
kaydet(fig, __file__)
