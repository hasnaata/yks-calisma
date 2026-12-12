import sys; sys.path.insert(0, "tools")
from cizim import *

# Yol d: x eksenini 6'da, y eksenini 8'de keser: 4x + 3y − 24 = 0. Çeşme O(0, 0). En kısa uzaklık 24/5.
fig, ax = sekil(4.6, 4.2)
eksenler(ax, x=(-1.2, 8.2), y=(-1.2, 9.6), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
xs = np.array([-0.6, 7.4]); ax.plot(xs, (24 - 4 * xs) / 3, color=SARI, lw=5, alpha=0.5)
ax.plot(xs, (24 - 4 * xs) / 3, color=SARI, lw=1.2)
nokta(ax, 6, 0, renk=YAZI); nokta(ax, 0, 8, renk=YAZI); nokta(ax, 0, 0, renk=MAVI)
ax.text(6.0, -0.35, "6", ha="center", va="top", fontsize=12)
ax.text(-0.3, 8.0, "8", ha="right", va="center", fontsize=12)
ax.text(0.25, 0.3, "Çeşme", fontsize=12, color=MAVI)
ax.text(4.6, 3.4, "yol", fontsize=13, color=SARI)
ax.text(8.0, -0.6, "km", fontsize=11, color=SOLUK, ha="right")
kaydet(fig, __file__)
