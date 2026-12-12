import sys; sys.path.insert(0, "tools")
from cizim import *

# Doğru eksenleri (6, 0) ve (0, −4) noktalarında keser: x/6 + y/(−4) = 1, yani 2x − 3y = 12.
fig, ax = sekil(5.4, 3.8)
eksenler(ax, x=(-1.5, 8.6), y=(-5.4, 2.4))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 9)); ax.set_xticklabels(["", "", "", "", "", "", "", "", "", ""])
ax.set_yticks(range(-5, 3)); ax.set_yticklabels([""] * 8)
xs = np.array([-0.9, 8.2]); ax.plot(xs, 2 / 3 * xs - 4, color=MAVI)
nokta(ax, 6, 0, renk=MAVI); nokta(ax, 0, -4, renk=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.95)
ax.text(5.8, 0.3, "(6, 0)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(0.3, -4.5, "(0, −4)", color=MAVI, fontsize=12, ha="left", va="top", bbox=kutu)
ax.text(1.0, 1.3, "x/6 + y/(−4) = 1", color=MAVI, fontsize=13, bbox=kutu)
kaydet(fig, __file__)
