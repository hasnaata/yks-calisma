import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x² − 1, [0, 2]: [0, 1] altta A1 = 2/3, [1, 2] üstte A2 = 4/3.
fig, ax = sekil(5, 3.8)
eksenler(ax, x=(-0.6, 2.7), y=(-1.5, 3.6))
ax.set_xticks([1, 2]); ax.set_xticklabels(["1", "2"])
ax.set_yticks([-1, 1, 2, 3]); ax.set_yticklabels(["−1", "1", "2", "3"])
t = np.linspace(0, 1, 100)
ax.fill_between(t, t * t - 1, 0, color=KIRMIZI_ACIK)
t = np.linspace(1, 2, 100)
ax.fill_between(t, t * t - 1, 0, color=YESIL_ACIK)
t2 = np.linspace(-0.5, 2.2, 200)
ax.plot(t2, t2 * t2 - 1, color=MAVI)
ax.plot([2, 2], [0, 3], color=YESIL, lw=1.4)
ax.text(0.38, -0.62, "A₁ = 2/3", fontsize=11, color=KIRMIZI, ha="center")
ax.text(1.72, 0.35, "A₂ = 4/3", fontsize=11, color=YESIL, ha="center")
ax.text(0.15, 2.6, "y = x² − 1", fontsize=12, color=MAVI)
kaydet(fig, __file__)
