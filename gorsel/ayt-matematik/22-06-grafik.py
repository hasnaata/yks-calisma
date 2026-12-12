import sys; sys.path.insert(0, "tools")
from cizim import *

# d: 2x + 3y − 12 = 0. x = 0 ise y = 4, y = 0 ise x = 6.
fig, ax = sekil(5.4, 3.8)
eksenler(ax, x=(-1.2, 8.2), y=(-1.4, 5.6), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.fill([0, 6, 0], [0, 0, 4], color=MAVI_ACIK)
xs = np.array([-0.9, 7.6]); ax.plot(xs, (12 - 2 * xs) / 3, color=MAVI)
nokta(ax, 0, 4, renk=MAVI); nokta(ax, 6, 0, renk=MAVI)
ax.text(0.25, 4.2, "(0, 4)", fontsize=12, color=MAVI)
ax.text(6.05, 0.3, "(6, 0)", fontsize=12, color=MAVI)
ax.text(-0.15, -0.2, "O", ha="right", va="top", fontsize=12)
ax.text(3.5, 2.4, "2x + 3y − 12 = 0", fontsize=12, color=MAVI, bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(1.7, 1.1, "Alan = 12", fontsize=12, color=YAZI)
kaydet(fig, __file__)
