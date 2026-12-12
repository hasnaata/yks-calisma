import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 20: −3 ≤ x < −1: (−3, 0)→(−1, 2) açık; f(−1) = 4; −1 < x < 2: (−1, 2)→(2, −1) açık; 2 ≤ x ≤ 4: (2, 3)→(4, 1).
fig, ax = sekil(6, 4.4)
eksenler(ax, x=(-3.8, 5.0), y=(-2.0, 4.8)); ax.set_aspect("equal")
ax.set_xticks([-3, -1, 2, 4]); ax.set_xticklabels(["−3", "−1", "2", "4"])
ax.set_yticks([-1, 1, 2, 3, 4]); ax.set_yticklabels(["−1", "1", "2", "3", "4"])
ax.plot([-3, -1], [0, 2], color=MAVI); ax.plot([-1, 2], [2, -1], color=MAVI); ax.plot([2, 4], [3, 1], color=MAVI)
for (px, py) in [(-1, 2), (2, -1)]: nokta(ax, px, py, renk=MAVI, dolu=False)
for (px, py) in [(-3, 0), (-1, 4), (2, 3), (4, 1)]: nokta(ax, px, py, renk=MAVI)
ax.plot([-1, -1], [0, 4], ":", color=SOLUK, lw=1.1); ax.plot([2, 2], [-1, 3], ":", color=SOLUK, lw=1.1)
ax.plot([-1, 0], [4, 4], ":", color=SOLUK, lw=1.1); ax.plot([0, 2], [3, 3], ":", color=SOLUK, lw=1.1)
ax.plot([-1, 0], [2, 2], ":", color=SOLUK, lw=1.1); ax.plot([4, 4], [0, 1], ":", color=SOLUK, lw=1.1)
ax.plot([0, 2], [-1, -1], ":", color=SOLUK, lw=1.1)
ax.text(3.3, 2.4, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
