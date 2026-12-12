import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² − 4x + 3, A(0, 3). A'da teğet d: y = −4x + 3, x eksenini B(3/4, 0) noktasında keser.
fig, ax = sekil(5.0, 4.4)
eksenler(ax, x=(-1.3, 4.6), y=(-2.0, 6.2))
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-0.75, 4.4, 200); ax.plot(xs, xs**2 - 4 * xs + 3, color=MAVI)
ls = np.linspace(-0.75, 1.25, 50); ax.plot(ls, -4 * ls + 3, color=KIRMIZI)
nokta(ax, 0, 3, renk=YESIL); nokta(ax, 0.75, 0, renk=KIRMIZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(0.15, 3.2, "A", color=YESIL, fontsize=13, bbox=kutu)
ax.text(0.6, -0.75, "B", color=KIRMIZI, fontsize=13, ha="right", bbox=kutu)
ax.text(-0.25, -0.45, "O", fontsize=12, ha="right")
ax.text(-0.55, 5.6, "d", color=KIRMIZI, fontsize=14, fontweight="bold")
ax.text(3.9, 5.4, "f", color=MAVI, fontsize=14, fontweight="bold")
kaydet(fig, __file__)
