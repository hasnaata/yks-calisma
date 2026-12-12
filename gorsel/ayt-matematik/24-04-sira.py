import sys; sys.path.insert(0, "tools")
from cizim import *

# A(3, 1). Yol 1: önce (2, 1) öteleme -> (5, 2), sonra orijin etrafında 90° -> (−2, 5).
# Yol 2: önce 90° dönme -> (−1, 3), sonra (2, 1) öteleme -> (1, 4).
fig, ax = sekil(5.6, 4.6)
eksenler(ax, x=(-3.4, 6.4), y=(-0.8, 6.2))
ax.set_aspect("equal")
ax.set_xticks(range(-3, 7)); ax.set_xticklabels(["", "−2", "−1", "", "1", "", "3", "", "5", ""])
ax.set_yticks(range(0, 7)); ax.set_yticklabels(["", "1", "2", "3", "4", "5", ""])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
def ok(p, q, renk, ls="-"):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8, ls=ls, shrinkA=6, shrinkB=6))
A = (3, 1)
nokta(ax, *A, renk=YAZI); ax.text(3.15, 0.45, "A(3, 1)", fontsize=12, bbox=kutu)
# yol 1 (mavi)
nokta(ax, 5, 2, renk=MAVI); ok(A, (5, 2), MAVI)
ax.text(5.15, 2.3, "(5, 2)", color=MAVI, fontsize=12, bbox=kutu)
nokta(ax, -2, 5, renk=MAVI); ok((5, 2), (-2, 5), MAVI, "--")
ax.text(-2.2, 5.35, "(−2, 5)", color=MAVI, fontsize=12, bbox=kutu)
# yol 2 (yeşil)
nokta(ax, -1, 3, renk=YESIL); ok(A, (-1, 3), YESIL, "--")
ax.text(-2.9, 2.45, "(−1, 3)", color=YESIL, fontsize=12, bbox=kutu)
nokta(ax, 1, 4, renk=YESIL); ok((-1, 3), (1, 4), YESIL)
ax.text(1.2, 4.25, "(1, 4)", color=YESIL, fontsize=12, bbox=kutu)
ax.text(-0.25, -0.45, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
