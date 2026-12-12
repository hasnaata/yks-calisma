import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x − 2, [0, 5]: [0, 2] altta üçgen A1 = 2, [2, 5] üstte üçgen A2 = 9/2.
fig, ax = sekil(5, 3.8)
eksenler(ax, x=(-0.6, 5.8), y=(-2.6, 3.8))
ax.set_xticks([1, 2, 3, 4, 5]); ax.set_xticklabels(["1", "2", "3", "4", "5"])
ax.set_yticks([-2, -1, 1, 2, 3]); ax.set_yticklabels(["−2", "−1", "1", "2", "3"])
ax.fill_between([0, 2], [-2, 0], 0, color=KIRMIZI_ACIK)
ax.fill_between([2, 5], [0, 3], color=YESIL_ACIK)
ax.plot([-0.3, 5.5], [-2.3, 3.5], color=MAVI)
ax.plot([5, 5], [0, 3], color=YESIL, lw=1.4)
ax.text(0.75, -0.7, "A₁ = 2", fontsize=12, color=KIRMIZI, ha="center")
ax.text(4.0, 0.7, "A₂ = 9/2", fontsize=12, color=YESIL, ha="center")
ax.text(2.6, 2.6, "y = x − 2", fontsize=12, color=MAVI, ha="right")
kaydet(fig, __file__)
