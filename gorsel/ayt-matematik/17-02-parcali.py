import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x² + 1 (x < 1), 5 (x = 1), 3x − 1 (x > 1). x = 1'de iki taraf 2'ye gider, f(1) = 5.
fig, ax = sekil(5.0, 4.6)
eksenler(ax, x=(-2.3, 3.0), y=(-0.6, 6.4)); ax.set_aspect("equal")
ax.set_xticks([1, 2]); ax.set_xticklabels(["1", "2"]); ax.set_yticks([1, 2, 5]); ax.set_yticklabels(["1", "2", "5"])
x1 = np.linspace(-2.2, 1, 200); ax.plot(x1, x1 ** 2 + 1, color=MAVI)
x2 = np.linspace(1, 2.0, 100); ax.plot(x2, 3 * x2 - 1, color=YESIL)
nokta(ax, 1, 2, renk=YAZI, dolu=False); nokta(ax, 1, 5, renk=SARI)
ax.plot([1, 1], [0, 5], ":", color=SOLUK, lw=1.1); ax.plot([0, 1], [2, 2], ":", color=SOLUK, lw=1.1); ax.plot([0, 1], [5, 5], ":", color=SOLUK, lw=1.1)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-2.1, 1.3, "x² + 1", color=MAVI, fontsize=13, bbox=kutu)
ax.text(1.85, 2.6, "3x − 1", color=YESIL, fontsize=13, bbox=kutu)
ax.text(1.15, 5.45, "f(1) = 5", color=SARI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
