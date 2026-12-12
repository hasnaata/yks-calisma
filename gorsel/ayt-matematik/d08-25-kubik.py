import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 25: f(x) = −(x − 1)^2 (x − 4). x = 1'de x eksenine teğet, (3, 4) yerel maksimum, x = 4'te ekseni keser.
fig, ax = sekil(5.6, 4.4)
eksenler(ax, x=(-1.6, 5.6), y=(-2.6, 5.6))
xs = np.linspace(-0.25, 4.45, 400)
ax.plot(xs, -(xs - 1) ** 2 * (xs - 4), color=MAVI)
ax.set_xticks(range(-1, 6)); ax.set_yticks(range(-2, 6))
ax.set_xticklabels(["−1", "", "1", "2", "3", "4", "5"]); ax.set_yticklabels(["−2", "−1", "", "1", "2", "3", "4", "5"])
nokta(ax, 1, 0, "", renk=MAVI); nokta(ax, 3, 4, "", renk=MAVI); nokta(ax, 4, 0, "", renk=MAVI)
ax.plot([3, 3], [0, 4], color=SOLUK, lw=1, ls="--"); ax.plot([0, 3], [4, 4], color=SOLUK, lw=1, ls="--")
ax.text(4.3, 2.4, "y = f(x)", color=MAVI, ha="left")
kaydet(fig, __file__)
