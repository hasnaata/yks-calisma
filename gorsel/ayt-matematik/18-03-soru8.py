import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x − 2: (0, −2) ve (4, 2) noktalarından geçer, f(2) = 0, f' = 1.
# g(x) = −2x + 6: (0, 6) ve (3, 0) noktalarından geçer, g(2) = 2, g' = −2.
fig, ax = sekil(5.4, 4.8)
eksenler(ax, x=(-1.4, 5.2), y=(-2.8, 7.0))
ax.set_aspect("equal")
ax.set_xticks(range(-1, 6)); ax.set_xticklabels(["", "", "", "2", "3", "4", ""])
ax.set_yticks(range(-2, 7)); ax.set_yticklabels(["−2", "", "", "", "2", "", "", "", "6"])
xs = np.array([-0.6, 4.9]); ax.plot(xs, xs - 2, color=MAVI)
xs = np.array([-0.4, 4.3]); ax.plot(xs, -2 * xs + 6, color=KIRMIZI)
for (px, py, r) in ((0, -2, MAVI), (4, 2, MAVI), (0, 6, KIRMIZI), (3, 0, KIRMIZI)):
    nokta(ax, px, py, renk=r)
ax.plot([4, 4], [0, 2], ":", color=SOLUK, lw=1.2); ax.plot([0, 4], [2, 2], ":", color=SOLUK, lw=1.2)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(1.0, -2.3, "y = f(x)", color=MAVI, fontsize=13, ha="left", va="center", bbox=kutu)
ax.text(0.55, 6.3, "y = g(x)", color=KIRMIZI, fontsize=13, ha="left", bbox=kutu)
kaydet(fig, __file__)
