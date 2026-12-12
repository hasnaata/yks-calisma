import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: fıskiye S(4, 3). Fidanlar: K(1, 1), L(8, 3), N(4, 9), P(0, 6), R(9, 5), T(−1, 2).
fig, ax = sekil(5.4, 5.0)
eksenler(ax, x=(-2.6, 10.6), y=(-1.6, 10.4))
ax.set_aspect("equal")
ax.set_xticks(range(-2, 11)); ax.set_xticklabels([str(i).replace("-", "−") if i % 2 == 0 and i != 0 else "" for i in range(-2, 11)])
ax.set_yticks(range(-1, 11)); ax.set_yticklabels([str(i) if i % 2 == 0 and i != 0 else "" for i in range(-1, 11)])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
nokta(ax, 4, 3, renk=MAVI)
ax.text(4.25, 3.25, "S", color=MAVI, fontsize=13, ha="left", bbox=kutu)
for ad, (x, y) in (("K", (1, 1)), ("L", (8, 3)), ("N", (4, 9)), ("P", (0, 6)), ("R", (9, 5)), ("T", (-1, 2))):
    nokta(ax, x, y, renk=YESIL)
    ax.text(x + (0.25 if ad != "T" else -0.1), y + 0.3, ad, color=YESIL, fontsize=13, ha="left" if ad != "T" else "right", bbox=kutu)
kaydet(fig, __file__)
