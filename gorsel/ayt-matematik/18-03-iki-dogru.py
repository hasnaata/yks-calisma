import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = 2x + 1: (0, 1) ve (1, 3) noktalarından geçer, eğim 2.
# g(x) = −2x + 4: (0, 4) ve (2, 0) noktalarından geçer, eğim −2.
# h = f·g için h'(1) = f'(1)g(1) + f(1)g'(1) = 2·2 + 3·(−2) = −2.
fig, ax = sekil(5.4, 4.4)
eksenler(ax, x=(-1.4, 3.9), y=(-1.4, 5.6))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 4)); ax.set_xticklabels(["", "", "1", "2", ""])
ax.set_yticks(range(-1, 6)); ax.set_yticklabels(["", "", "1", "2", "3", "4", ""])
xs = np.array([-1.2, 2.3]); ax.plot(xs, 2 * xs + 1, color=MAVI)
xs = np.array([-0.7, 3.0]); ax.plot(xs, -2 * xs + 4, color=KIRMIZI)
for (px, py, r) in ((0, 1, MAVI), (1, 3, MAVI), (0, 4, KIRMIZI), (2, 0, KIRMIZI), (1, 2, KIRMIZI)):
    nokta(ax, px, py, renk=r)
for (px, py) in ((1, 3), (1, 2)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2); ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(2.15, 4.5, "y = f(x)", color=MAVI, fontsize=13, ha="left", bbox=kutu)
ax.text(2.55, -0.9, "y = g(x)", color=KIRMIZI, fontsize=13, ha="left", bbox=kutu)
kaydet(fig, __file__)
