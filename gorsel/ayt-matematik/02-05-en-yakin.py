import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x², d: y = 2x − 5 (kesişmez). Paralel teğet y = 2x − 1, değme noktası A(1, 1).
# A'dan d'ye dikmenin ayağı: (1, 1) + t(2, −1), 2(1 + 2t) − 5 = 1 − t → t = 0,8 → H(2,6; 0,2).
fig, ax = sekil(5.0, 4.6)
eksenler(ax, x=(-2.2, 4.2), y=(-3.0, 5.2)); ax.set_aspect("equal")
ax.set_xticks(range(-2, 5)); ax.set_xticklabels([]); ax.set_yticks(range(-3, 6)); ax.set_yticklabels([])
xs = np.linspace(-2.1, 2.25, 200); ax.plot(xs, xs**2, color=MAVI)
ls = np.linspace(-0.6, 4.1, 50)
ax.plot(ls, 2 * ls - 5, color=KIRMIZI)
ls2 = np.linspace(-0.9, 3.0, 50); ax.plot(ls2, 2 * ls2 - 1, "--", color=YESIL, lw=1.8)
ax.plot([1, 2.6], [1, 0.2], ":", color=SOLUK, lw=1.6)
nokta(ax, 1, 1, renk=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(0.75, 1.25, "A(1, 1)", color=YESIL, fontsize=12, ha="right", bbox=kutu)
ax.text(2.2, -2.1, "d: y = 2x − 5", color=KIRMIZI, fontsize=12, ha="left", bbox=kutu)
ax.text(-0.2, -0.95, "y = 2x − 1", color=YESIL, fontsize=12, ha="right", bbox=kutu)
ax.text(-1.9, 4.6, "y = x²", color=MAVI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
