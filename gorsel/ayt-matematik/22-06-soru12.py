import sys; sys.path.insert(0, "tools")
from cizim import *

# d1: (0, 4) ve (4, 0); d2: (−2, 0) ve (0, 2). Kesim (1, 3). Taralı üçgen: (−2, 0), (4, 0), (1, 3); alan 9.
fig, ax = sekil(5.2, 3.8)
eksenler(ax, x=(-3.4, 5.6), y=(-1.0, 5.0), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.fill([-2, 4, 1], [0, 0, 3], color=SARI_ACIK)
xs = np.array([-0.6, 5.0]); ax.plot(xs, 4 - xs, color=MAVI)
xs2 = np.array([-3.0, 2.3]); ax.plot(xs2, xs2 + 2, color=YESIL)
for (x, y) in [(0, 4), (4, 0), (-2, 0), (0, 2)]:
    nokta(ax, x, y, renk=YAZI)
ax.text(-0.2, 4.0, "4", ha="right", va="center", fontsize=12)
ax.text(-0.2, 2.15, "2", ha="right", va="center", fontsize=12)
ax.text(4.0, -0.25, "4", ha="center", va="top", fontsize=12)
ax.text(-2.0, -0.25, "−2", ha="center", va="top", fontsize=12)
ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=12)
ax.text(5.0, -1.0, "d₁", fontsize=13, color=MAVI)
ax.text(2.3, 4.4, "d₂", fontsize=13, color=YESIL)
kaydet(fig, __file__)
