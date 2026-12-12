import sys; sys.path.insert(0, "tools")
from cizim import *

# d: y = 2x + 1, 3 birim sağa ötelenir: d': y = 2x − 5.
# (0, 1) → (3, 1) ve (−1, −1) → (2, −1).
fig, ax = sekil(5.4, 5.0)
eksenler(ax, x=(-3.2, 5.2), y=(-4.2, 5.2))
ax.set_aspect("equal")
ax.set_xticks(range(-3, 6)); ax.set_xticklabels(["", "", "", "", "", "2", "3", "", ""])
ax.set_yticks(range(-4, 6)); ax.set_yticklabels(["", "", "", "", "", "", "", "", "", ""])
xs = np.array([-2.6, 2.0]); ax.plot(xs, 2 * xs + 1, color=MAVI)
xs = np.array([0.4, 5.0]); ax.plot(xs, 2 * xs - 5, color=YESIL)
ok = dict(arrowstyle="-|>", lw=1.6, mutation_scale=14, color=SARI)
for (px, py) in ((0, 1), (-1, -1)):
    ax.annotate("", xy=(px + 2.85, py), xytext=(px + 0.1, py), arrowprops=ok)
    nokta(ax, px, py, renk=MAVI); nokta(ax, px + 3, py, renk=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-0.15, 1.35, "(0, 1)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(3.2, 1.0, "(3, 1)", color=YESIL, fontsize=12, va="center", bbox=kutu)
ax.text(-1.2, -1.0, "(−1, −1)", color=MAVI, fontsize=12, ha="right", va="center", bbox=kutu)
ax.text(2.2, -1.35, "(2, −1)", color=YESIL, fontsize=12, va="top", bbox=kutu)
ax.text(-2.9, 3.3, "d: y = 2x + 1", color=MAVI, fontsize=12, bbox=kutu)
ax.text(2.0, -3.3, "d′: y = 2x − 5", color=YESIL, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
