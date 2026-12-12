import sys; sys.path.insert(0, "tools")
from cizim import *

# (x + 3)^2 + (y − 4)^2 = 25: merkez M(−3, 4), r = 5. En sağ, en sol, en üst, en alt noktalar.
fig, ax = sekil(5.0, 5.0)
eksenler(ax, x=(-9.2, 3.4), y=(-2.2, 10.2))
ax.set_aspect("equal")
ax.set_xticks([-8, -3, 2]); ax.set_xticklabels(["−8", "−3", "2"])
ax.set_yticks([-1, 9]); ax.set_yticklabels(["−1", "9"])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.add_patch(patches.Circle((-3, 4), 5, fill=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0.2))
ax.add_patch(patches.Circle((-3, 4), 5, fill=False, edgecolor=MAVI, lw=2.2, zorder=3))
ax.plot([-3, 2], [4, 4], "--", color=KIRMIZI, lw=1.6)
for p in ((2, 4), (-8, 4), (-3, 9), (-3, -1)): nokta(ax, *p, renk=MAVI)
nokta(ax, -3, 4, renk=KIRMIZI)
ax.text(-3.2, 4.3, "M(−3, 4)", color=KIRMIZI, fontsize=12, ha="right", bbox=kutu)
ax.text(-0.5, 4.3, "r = 5", color=KIRMIZI, fontsize=12, ha="center", bbox=kutu)
kaydet(fig, __file__)
