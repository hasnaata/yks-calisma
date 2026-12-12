import sys; sys.path.insert(0, "tools")
from cizim import *

# y = f'(x) doğrusu: (1, 0) ve (0, −2) noktalarından geçer, f'(x) = 2x − 2.
fig, ax = sekil(4.6, 4.2)
eksenler(ax, x=(-1.8, 3.4), y=(-3.4, 3.4))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 4)); ax.set_xticklabels([])
ax.text(1.22, -0.55, "1", color=YAZI, fontsize=13, ha="center")
ax.set_yticks(range(-3, 4)); ax.set_yticklabels(["", "−2", "", "", "", "", ""])
xs = np.array([-0.6, 2.6]); ax.plot(xs, 2 * xs - 2, color=MAVI)
nokta(ax, 1, 0, renk=MAVI); nokta(ax, 0, -2, renk=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(2.0, 2.9, "y = f′(x)", color=MAVI, fontsize=13, ha="right", bbox=kutu)
kaydet(fig, __file__)
