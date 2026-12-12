import sys; sys.path.insert(0, "tools")
from cizim import *

# A(−4, 3): y eksenine uzaklık |−4| = 4, x eksenine uzaklık |3| = 3
fig, ax = sekil(5.4, 4.0)
eksenler(ax, x=(-5.4, 2.0), y=(-1.2, 4.3))
ax.set_aspect("equal")
ax.set_xticks([-4, -3, -2, -1, 1]); ax.set_yticks([1, 2, 3])
ax.set_xticklabels(["−4", "", "", "", "1"]); ax.set_yticklabels(["", "", ""])
ax.plot([-4, 0], [3, 3], color=MAVI, lw=2.4); ax.plot([-4, -4], [0, 3], color=KIRMIZI, lw=2.4)
nokta(ax, -4, 3, "A(−4, 3)", dx=-1.0, dy=0.35)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
ax.text(-1.9, 2.45, "y eksenine: |−4| = 4", color=MAVI, ha="center", fontsize=12, bbox=kutu)
ax.text(-3.85, 1.5, "x eksenine:\n|3| = 3", color=KIRMIZI, ha="left", va="center", fontsize=12, bbox=kutu)
kaydet(fig, __file__)
