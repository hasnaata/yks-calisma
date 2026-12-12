import sys; sys.path.insert(0, "tools")
from cizim import *

# Gelir G(x) = 80x, gider C(x) = 3000 + 40x. Grafikte (0, 3000), (50, 4000), (50, 5000).
fig, ax = sekil(5.8, 4.0)
eksenler(ax, x=(0, 112), y=(0, 9200))
ax.set_xticks([10, 20, 30, 40, 50, 60, 70, 80, 90, 100]); ax.set_xticklabels(["", "", "", "", "50", "", "", "", "", "100"])
ax.set_yticks([1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000]); ax.set_yticklabels(["", "", "3000", "4000", "5000", "", "", "8000"])
xs = np.array([0, 100]); ax.plot(xs, 80 * xs, color=MAVI); ax.plot(xs, 3000 + 40 * xs, color=KIRMIZI)
for yv in (4000, 5000):
    ax.plot([50, 50], [0, yv], ":", color=SOLUK, lw=1.2); ax.plot([0, 50], [yv, yv], ":", color=SOLUK, lw=1.2)
nokta(ax, 0, 3000, renk=KIRMIZI); nokta(ax, 50, 4000, renk=MAVI); nokta(ax, 50, 5000, renk=KIRMIZI)
ax.text(96, 8500, "gelir", color=MAVI, fontsize=13, ha="right", fontweight="bold")
ax.text(97, 5700, "gider", color=KIRMIZI, fontsize=13, ha="right", fontweight="bold")
ax.text(111, 300, "ürün", ha="right", fontsize=12, color=SOLUK)
ax.text(3, 8900, "TL", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
