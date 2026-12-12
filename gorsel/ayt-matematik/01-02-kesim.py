import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² − 2x − 8 = (x + 2)(x − 4). x eksenini A(−2, 0), B(4, 0); y eksenini C(0, −8) noktasında keser.
fig, ax = sekil(5.2, 4.8)
eksenler(ax, x=(-4, 6.2), y=(-10, 8))
ax.set_xticks(range(-3, 7)); ax.set_xticklabels([]); ax.set_yticks(range(-10, 9, 2)); ax.set_yticklabels([])
xs = np.linspace(-3.4, 5.4, 200); ax.plot(xs, xs**2 - 2 * xs - 8, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
nokta(ax, -2, 0, renk=KIRMIZI); nokta(ax, 4, 0, renk=KIRMIZI); nokta(ax, 0, -8, renk=YESIL)
ax.text(-2.25, 0.6, "A(−2, 0)", color=KIRMIZI, fontsize=12, ha="right", bbox=kutu)
ax.text(4.25, 0.6, "B(4, 0)", color=KIRMIZI, fontsize=12, ha="left", bbox=kutu)
ax.text(-0.3, -8.3, "C(0, −8)", color=YESIL, fontsize=12, ha="right", va="top", bbox=kutu)
ax.text(5.0, 6.3, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
