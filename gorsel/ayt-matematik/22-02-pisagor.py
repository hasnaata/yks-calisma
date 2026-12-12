import sys; sys.path.insert(0, "tools")
from cizim import *

# A(1, 2), B(7, 10), dik köşe C(7, 2): yatay 6, dikey 8, |AB| = 10.
fig, ax = sekil(5.0, 5.2)
eksenler(ax, x=(-0.8, 9.2), y=(-0.8, 11.4))
ax.set_aspect("equal")
ax.set_xticks(range(0, 10)); ax.set_xticklabels(["", "1", "", "", "", "", "", "7", "", ""])
ax.set_yticks(range(0, 12)); ax.set_yticklabels(["", "", "2", "", "", "", "", "", "", "", "10", ""])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.plot([1, 7], [2, 10], color=MAVI)
ax.plot([1, 7], [2, 2], "--", color=SARI, lw=1.8); ax.plot([7, 7], [2, 10], "--", color=SARI, lw=1.8)
ax.plot([6.5, 6.5, 7], [2, 2.5, 2.5], color=SARI, lw=1.2)
for (px, py) in ((1, 2), (7, 10)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2); ax.plot([0, px], [py, py], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 2, renk=MAVI); nokta(ax, 7, 10, renk=MAVI); nokta(ax, 7, 2, renk=SARI)
ax.text(0.9, 2.5, "A(1, 2)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(6.8, 10.5, "B(7, 10)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(7.3, 1.4, "C(7, 2)", color=SARI, fontsize=12, ha="left", bbox=kutu)
ax.text(4.0, 1.0, "7 − 1 = 6", color=SARI, fontsize=12, ha="center", bbox=kutu)
ax.text(7.3, 6.0, "10 − 2 = 8", color=SARI, fontsize=12, ha="left", bbox=kutu)
ax.text(3.1, 6.9, "|AB| = 10", color=MAVI, fontsize=13, ha="center", rotation=0, bbox=kutu)
kaydet(fig, __file__)
