import sys; sys.path.insert(0, "tools")
from cizim import *

# y = |x − 1|, [0, 3]: sol üçgen alanı 1/2, sağ üçgen alanı 2, toplam 5/2.
fig, ax = sekil(5, 3.4)
eksenler(ax, x=(-0.6, 3.8), y=(0, 2.8))
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["1", "2", "3"])
ax.set_yticks([1, 2]); ax.set_yticklabels(["1", "2"])
ax.fill_between([0, 1], [1, 0], color=MAVI_ACIK)
ax.fill_between([1, 3], [0, 2], color=YESIL_ACIK)
ax.plot([-0.4, 1], [1.4, 0], color=MAVI); ax.plot([1, 3.4], [0, 2.4], color=YESIL)
ax.plot([3, 3], [0, 2], color=YESIL, lw=1.4)
ax.text(0.33, 0.18, "1/2", fontsize=13, color=MAVI, ha="center")
ax.text(2.4, 0.45, "2", fontsize=16, color=YESIL, ha="center")
ax.text(0.05, 1.55, "y = 1 − x", fontsize=12, color=MAVI)
ax.text(1.55, 1.75, "y = x − 1", fontsize=12, color=YESIL)
kaydet(fig, __file__)
