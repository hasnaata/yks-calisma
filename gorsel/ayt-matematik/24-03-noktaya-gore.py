import sys; sys.path.insert(0, "tools")
from cizim import *

# A(1, 5), B(3, 2) orta nokta; A'(5, −1). |AB| = |BA'| = √13.
fig, ax = sekil(4.8, 4.6)
eksenler(ax, x=(-0.8, 6.4), y=(-2.0, 6.0))
ax.set_aspect("equal")
ax.set_xticks(range(0, 7)); ax.set_xticklabels(["", "1", "", "3", "", "5", ""])
ax.set_yticks(range(-2, 7)); ax.set_yticklabels(["", "−1", "", "", "2", "", "", "5", ""])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([1, 5], [5, -1], color=SOLUK, lw=1.6, ls="--")
nokta(ax, 1, 5, renk=MAVI); nokta(ax, 3, 2, renk=KIRMIZI); nokta(ax, 5, -1, renk=YESIL)
ax.text(1.2, 5.2, "A(1, 5)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(3.25, 2.2, "B(3, 2)", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(5.2, -0.9, "A'(5, −1)", color=YESIL, fontsize=12, bbox=kutu)
# eşit uzunluk çentikleri
for (mx, my) in ((2, 3.5), (4, 0.5)):
    ax.plot([mx - 0.17, mx + 0.17], [my - 0.11, my + 0.11], color=SOLUK, lw=1.8)
ax.text(-0.2, -0.45, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
