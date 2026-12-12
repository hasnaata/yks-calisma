import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: Otobüs. (0, 0), (2, 150), (3, 150) mola, (5, 290).
# [0, 2]: 75 km/sa; [2, 3]: 0; [3, 5]: 70 km/sa; [0, 5]: 58 km/sa.
P = [(0, 0), (2, 150), (3, 150), (5, 290)]
fig, ax = sekil(5.4, 4.0)
eksenler(ax, x=(0, 5.9), y=(0, 330))
ax.set_xticks([1, 2, 3, 4, 5]); ax.set_xticklabels(["", "2", "3", "", "5"])
ax.set_yticks([150, 290]); ax.set_yticklabels(["150", "290"])
xs, ys = zip(*P); ax.plot(xs, ys, color=MAVI)
for x0, y0 in P[1:]:
    ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2); ax.plot([0, x0], [y0, y0], ":", color=SOLUK, lw=1.2)
for x0, y0 in P: nokta(ax, x0, y0, renk=MAVI)
ax.text(5.85, 10, "saat", ha="right", fontsize=12, color=SOLUK)
ax.text(0.1, 315, "yol (km)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
