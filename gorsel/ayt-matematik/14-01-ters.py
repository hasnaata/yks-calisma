import sys; sys.path.insert(0, "tools")
from cizim import *

# y = 2^x ile y = log_2 x, y = x doğrusuna göre simetrik. (0, 1) <-> (1, 0), (2, 4) <-> (4, 2).
fig, ax = sekil(5.2, 5.2)
eksenler(ax, x=(-3.2, 5.6), y=(-3.2, 5.6)); ax.set_aspect("equal")
ax.set_xticks(range(-3, 6)); ax.set_yticks(range(-3, 6)); ax.set_xticklabels([]); ax.set_yticklabels([])
xs = np.linspace(-3.2, np.log2(5.6), 200); ax.plot(xs, 2 ** xs, color=MAVI)
xs = np.linspace(2 ** -3.2, 5.6, 300); ax.plot(xs, np.log2(xs), color=YESIL)
ax.plot([-3.2, 5.6], [-3.2, 5.6], "--", color=KIRMIZI, lw=1.4)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for (p, q) in [(0, 1), (2, 4)]:
    nokta(ax, p, q, renk=MAVI); nokta(ax, q, p, renk=YESIL)
    ax.plot([p, q], [q, p], ":", color=SOLUK, lw=1.2)
ax.text(-0.95, 1.25, "(0, 1)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(1.0, -0.55, "(1, 0)", color=YESIL, fontsize=12, bbox=kutu)
ax.text(0.65, 4.15, "(2, 4)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(4.1, 1.45, "(4, 2)", color=YESIL, fontsize=12, bbox=kutu)
ax.text(1.75, 5.2, "y = 2ˣ", color=MAVI, fontsize=13, bbox=kutu)
ax.text(3.9, 2.55, "y = log₂x", color=YESIL, fontsize=13, bbox=kutu)
ax.text(4.3, 4.85, "y = x", color=KIRMIZI, fontsize=13, bbox=kutu)
kaydet(fig, __file__)
