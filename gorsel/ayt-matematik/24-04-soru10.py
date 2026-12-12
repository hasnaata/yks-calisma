import sys; sys.path.insert(0, "tools")
from cizim import *

# T: (1, 1), (3, 1), (1, 2). T': (−1, −2), (−3, −2), (−1, −1)  [y eksenine göre simetri, sonra 3 birim aşağı]
fig, ax = sekil(5.0, 4.4)
eksenler(ax, x=(-4.2, 4.2), y=(-3.4, 3.0))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 5)); ax.set_xticklabels(["", "−3", "", "−1", "", "1", "", "3", ""])
ax.set_yticks(range(-3, 4)); ax.set_yticklabels(["", "−2", "−1", "", "1", "2", ""])
ax.add_patch(patches.Polygon([(1, 1), (3, 1), (1, 2)], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2, zorder=3))
ax.add_patch(patches.Polygon([(-1, -2), (-3, -2), (-1, -1)], closed=True, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2, zorder=3))
ax.text(1.9, 1.85, "T", color=MAVI, fontsize=14, fontweight="bold")
ax.text(-2.3, -2.75, "T'", color=YESIL, fontsize=14, fontweight="bold")
kaydet(fig, __file__)
