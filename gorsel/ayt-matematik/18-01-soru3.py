import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 3 − 0,5(x − 2) + 0,25(x − 2)²; A(2, 3) noktasındaki teğet y = −0,5x + 4, B(6, 1) teğet üzerinde.
fig, ax = sekil(5.6, 4.0)
eksenler(ax, x=(-0.8, 7.6), y=(-0.8, 5.6))
ax.set_aspect("equal")
ax.set_xticks(range(0, 8)); ax.set_xticklabels(["", "", "2", "", "", "", "6", ""])
ax.set_yticks(range(0, 6)); ax.set_yticklabels(["", "1", "", "3", "", ""])
xs = np.linspace(-0.3, 5.9, 200); ax.plot(xs, 3 - 0.5 * (xs - 2) + 0.25 * (xs - 2)**2, color=MAVI)
xs = np.array([-0.5, 7.4]); ax.plot(xs, -0.5 * xs + 4, color=YESIL, lw=1.8)
for (px, py) in ((2, 3), (6, 1)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2); ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
nokta(ax, 2, 3, renk=MAVI); nokta(ax, 6, 1, renk=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(2.1, 3.35, "A", color=MAVI, fontsize=13, bbox=kutu)
ax.text(6.1, 1.3, "B", color=YESIL, fontsize=13, bbox=kutu)
ax.text(5.2, 5.0, "y = f(x)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(7.3, 0.6, "d", color=YESIL, fontsize=14, fontweight="bold")
kaydet(fig, __file__)
