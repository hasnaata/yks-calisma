import sys; sys.path.insert(0, "tools")
from cizim import *

# A(1, 3), B(5, 1); x ekseni üzerinde ikisine eşit uzaklıktaki nokta P(2, 0): |PA| = |PB| = √10.
fig, ax = sekil(5.0, 3.6)
eksenler(ax, x=(-0.8, 6.4), y=(-0.9, 4.2))
ax.set_aspect("equal")
ax.set_xticks(range(0, 7)); ax.set_xticklabels(["", "1", "", "", "", "5", ""])
ax.set_yticks(range(0, 5)); ax.set_yticklabels(["", "1", "", "3", ""])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([2, 1], [0, 3], color=YESIL); ax.plot([2, 5], [0, 1], color=YESIL)
nokta(ax, 1, 3, renk=MAVI); nokta(ax, 5, 1, renk=MAVI); nokta(ax, 2, 0, renk=KIRMIZI)
ax.text(1.15, 3.25, "A(1, 3)", color=MAVI, fontsize=12, ha="left", bbox=kutu)
ax.text(5.1, 1.3, "B(5, 1)", color=MAVI, fontsize=12, ha="left", bbox=kutu)
ax.text(2.1, -0.55, "P(2, 0)", color=KIRMIZI, fontsize=12, ha="left", bbox=kutu)
ax.text(0.85, 1.5, "√10", color=YESIL, fontsize=12, ha="right", bbox=kutu)
ax.text(3.4, 0.85, "√10", color=YESIL, fontsize=12, ha="center", va="bottom", bbox=kutu)
kaydet(fig, __file__)
