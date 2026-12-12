import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² − 4x + 5; f(1) = 2, f'(1) = −2. Teğet: y = −2x + 4, (0, 4), (1, 2), (2, 0) noktalarından geçer.
fig, ax = sekil(5.0, 4.6)
eksenler(ax, x=(-1.3, 4.8), y=(-1.6, 6.2))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 5)); ax.set_xticklabels(["", "", "1", "2", "", ""])
ax.set_yticks(range(-1, 7)); ax.set_yticklabels(["", "", "", "2", "", "4", "", ""])
xs = np.linspace(-0.2, 4.2, 200); ax.plot(xs, xs ** 2 - 4 * xs + 5, color=MAVI)
xs = np.array([-0.6, 2.6]); ax.plot(xs, -2 * xs + 4, color=KIRMIZI, lw=1.8)
nokta(ax, 1, 2, renk=YAZI); nokta(ax, 0, 4, renk=KIRMIZI); nokta(ax, 2, 0, renk=KIRMIZI)
ax.plot([1, 1], [0, 2], ":", color=SOLUK, lw=1.2); ax.plot([0, 1], [2, 2], ":", color=SOLUK, lw=1.2)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(3.0, 5.6, "y = f(x)", color=MAVI, fontsize=13, ha="right", bbox=kutu)
ax.text(2.8, -0.9, "d", color=KIRMIZI, fontsize=14, ha="left", bbox=kutu)
kaydet(fig, __file__)
