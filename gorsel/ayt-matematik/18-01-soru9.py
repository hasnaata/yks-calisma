import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 0,25x² + 0,5x + 2; A(2, 4) noktasındaki teğet y = 1,5x + 1, y eksenini (0, 1)'de keser.
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(-2.2, 4.6), y=(-1.0, 7.4))
ax.set_aspect("equal")
ax.set_xticks(range(-2, 5)); ax.set_xticklabels(["", "", "", "", "2", "", ""])
ax.set_yticks(range(-1, 8)); ax.set_yticklabels(["", "", "1", "", "", "4", "", "", ""])
xs = np.linspace(-2.1, 3.9, 200); ax.plot(xs, 0.25 * xs**2 + 0.5 * xs + 2, color=MAVI)
xs = np.array([-1.3, 4.2]); ax.plot(xs, 1.5 * xs + 1, color=YESIL, lw=1.8)
ax.plot([2, 2], [0, 4], ":", color=SOLUK, lw=1.2); ax.plot([0, 2], [4, 4], ":", color=SOLUK, lw=1.2)
nokta(ax, 2, 4, renk=MAVI); nokta(ax, 0, 1, renk=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(1.85, 4.3, "A", color=MAVI, fontsize=13, ha="right", bbox=kutu)
ax.text(-1.9, 2.75, "y = f(x)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(4.2, 6.6, "d", color=YESIL, fontsize=14, fontweight="bold")
kaydet(fig, __file__)
