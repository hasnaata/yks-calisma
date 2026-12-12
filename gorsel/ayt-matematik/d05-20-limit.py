import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 20: [−4, −1): y = x + 4 (delik (−1, 3)); [−1, 2): y = −2x + 2, f(−1) = 4, delik (2, −2);
# f(2) = 1 (yalnız nokta); (2, 4]: y = 2x − 6.
fig, ax = sekil(6, 4.8)
eksenler(ax, x=(-4.8, 4.9), y=(-3.2, 5.0))
ax.set_aspect("equal")
ax.set_xticks([-4, -3, -2, -1, 1, 2, 3, 4]); ax.set_xticklabels(["−4", "−3", "−2", "−1", "1", "2", "3", "4"])
ax.set_yticks([-3, -2, -1, 1, 2, 3, 4]); ax.set_yticklabels(["−3", "−2", "−1", "1", "2", "3", "4"])
ax.plot([-4, -1], [0, 3], color=MAVI)
ax.plot([-1, 2], [4, -2], color=MAVI)
ax.plot([2, 4], [-2, 2], color=MAVI)
for (px, py) in [(-1, 3), (2, -2)]: nokta(ax, px, py, renk=MAVI, dolu=False)
for (px, py) in [(-4, 0), (-1, 4), (2, 1), (4, 2)]: nokta(ax, px, py, renk=MAVI)
ax.text(3.4, 2.2, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
