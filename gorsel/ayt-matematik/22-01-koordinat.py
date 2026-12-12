import sys; sys.path.insert(0, "tools")
from cizim import *

# A(3, 2) ve B(2, 3): sıra önemli
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-1.6, 5.2), y=(-1.4, 4.6))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 5)); ax.set_yticks(range(-1, 5))
ax.set_xticklabels(["", "", "1", "2", "3", "4"]); ax.set_yticklabels(["−1", "", "1", "2", "3", "4"])
ax.plot([3, 3], [0, 2], color=MAVI, ls="--", lw=1.4); ax.plot([0, 3], [2, 2], color=MAVI, ls="--", lw=1.4)
ax.plot([2, 2], [0, 3], color=YESIL, ls="--", lw=1.4); ax.plot([0, 2], [3, 3], color=YESIL, ls="--", lw=1.4)
nokta(ax, 3, 2, "A(3, 2)", dx=0.15, dy=0.12, renk=MAVI)
nokta(ax, 2, 3, "B(2, 3)", dx=0.15, dy=0.12, renk=YESIL)
nokta(ax, 0, 0, "O(0, 0)", dx=-1.5, dy=0.15)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.85)
ax.text(5.1, -0.75, "x ekseni\n(apsis)", fontsize=11, ha="right", va="center", color=SOLUK, bbox=kutu)
ax.text(0.15, 4.4, "y ekseni (ordinat)", fontsize=11, ha="left", va="center", color=SOLUK, bbox=kutu)
kaydet(fig, __file__)
