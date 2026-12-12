import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (x − 1)²/2 + 1; f(3) = 3, f'(3) = 2. Teğet: y = 2x − 3, (0, −3) ve (3, 3) noktalarından geçer.
fig, ax = sekil(5.2, 4.8)
eksenler(ax, x=(-1.3, 5.2), y=(-3.8, 6.6))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 6)); ax.set_xticklabels(["", "", "1", "2", "3", "4", ""])
ax.set_yticks(range(-3, 7)); ax.set_yticklabels(["−3", "", "", "", "", "", "3", "4", "5", ""])
xs = np.linspace(-1.1, 4.5, 200); ax.plot(xs, (xs - 1) ** 2 / 2 + 1, color=MAVI)
xs = np.array([-0.3, 4.6]); ax.plot(xs, 2 * xs - 3, color=KIRMIZI, lw=1.8)
nokta(ax, 3, 3, renk=YAZI); nokta(ax, 0, -3, renk=KIRMIZI)
ax.plot([3, 3], [0, 3], ":", color=SOLUK, lw=1.2); ax.plot([0, 3], [3, 3], ":", color=SOLUK, lw=1.2)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(0.3, 5.6, "y = f(x)", color=MAVI, fontsize=13, ha="left", bbox=kutu)
ax.text(4.0, 2.2, "teğet", color=KIRMIZI, fontsize=13, ha="left", bbox=kutu)
kaydet(fig, __file__)
