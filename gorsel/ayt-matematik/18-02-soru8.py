import sys; sys.path.insert(0, "tools")
from cizim import *

# İki doğru parçası: (0, −1)'den (2, 3)'e (eğim 2), (2, 3)'ten (5, 0)'a (eğim −1).
fig, ax = sekil(5.4, 3.8)
eksenler(ax, x=(-0.8, 6.0), y=(-1.8, 4.2))
ax.set_aspect("equal")
ax.set_xticks(range(0, 6)); ax.set_xticklabels(["", "", "2", "", "", "5"])
ax.set_yticks(range(-1, 4)); ax.set_yticklabels(["−1", "", "", "", "3"])
ax.plot([0, 2], [-1, 3], color=MAVI); ax.plot([2, 5], [3, 0], color=MAVI)
ax.plot([2, 2], [0, 3], ":", color=SOLUK, lw=1.2); ax.plot([0, 2], [3, 3], ":", color=SOLUK, lw=1.2)
nokta(ax, 0, -1, renk=MAVI); nokta(ax, 2, 3, renk=MAVI); nokta(ax, 5, 0, renk=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(3.6, 2.3, "y = f(x)", color=MAVI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
