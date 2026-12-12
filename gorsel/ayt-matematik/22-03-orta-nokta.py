import sys; sys.path.insert(0, "tools")
from cizim import *

# A(2, 1), B(6, 7), orta nokta M(4, 4). İzdüşümler: x'te 2, 4, 6; y'de 1, 4, 7.
fig, ax = sekil(4.8, 5.0)
eksenler(ax, x=(-0.8, 7.6), y=(-0.8, 8.4))
ax.set_aspect("equal")
ax.set_xticks(range(0, 8)); ax.set_xticklabels(["", "", "2", "", "4", "", "6", ""])
ax.set_yticks(range(0, 9)); ax.set_yticklabels(["", "1", "", "", "4", "", "", "7", ""])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([2, 6], [1, 7], color=MAVI)
for (px, py, r) in ((2, 1, MAVI), (6, 7, MAVI), (4, 4, KIRMIZI)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2); ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
    nokta(ax, px, py, renk=r)
ax.text(2.2, 0.55, "A(2, 1)", color=MAVI, fontsize=12, ha="left", bbox=kutu)
ax.text(5.8, 7.4, "B(6, 7)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(4.25, 3.6, "M(4, 4)", color=KIRMIZI, fontsize=12, ha="left", bbox=kutu)
# eşit parça işaretleri
for (cx, cy) in ((3, 2.5), (5, 5.5)):
    ax.plot([cx - 0.17, cx + 0.17], [cy + 0.11, cy - 0.11], color=MAVI, lw=1.6)
kaydet(fig, __file__)
