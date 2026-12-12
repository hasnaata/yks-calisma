import sys; sys.path.insert(0, "tools")
from cizim import *

# A(−1, −2), B(4, −2), C(2, 2): taban 5, yükseklik 4, alan 10
fig, ax = sekil(5.4, 4.4)
eksenler(ax, x=(-2.2, 5.3), y=(-3.0, 3.2))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 5)); ax.set_yticks(range(-2, 3))
ax.set_xticklabels(["−1", "", "", "", "", "4"]); ax.set_yticklabels(["", "", "", "1", "2"])
ax.add_patch(patches.Polygon([(-1, -2), (4, -2), (2, 2)], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2, alpha=0.95))
ax.plot([2, 2], [-2, 2], color=KIRMIZI, ls="--", lw=1.6)
nokta(ax, -1, -2, "A(−1, −2)", dx=-0.6, dy=-0.55)
nokta(ax, 4, -2, "B(4, −2)", dx=-0.4, dy=-0.55)
nokta(ax, 2, 2, "C(2, 2)", dx=0.18, dy=0.1)
nokta(ax, 2, -2, "H", dx=0.1, dy=-0.5, renk=KIRMIZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.85)
ax.text(2.15, -0.6, "h = 4", color=KIRMIZI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
