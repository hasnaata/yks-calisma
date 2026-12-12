import sys; sys.path.insert(0, "tools")
from cizim import *

# Ağaçlar A(−2, 1), B(7, −2), C(4, 7); bank P(0, −2). G(3, 2), |GP| = 5.
fig, ax = sekil(5.4, 5.4)
eksenler(ax, x=(-3.4, 8.4), y=(-3.4, 8.4))
ax.set_aspect("equal")
ax.set_xticks(range(-3, 9)); ax.set_xticklabels(["−3", "−2", "−1", "", "1", "2", "3", "4", "5", "6", "7", "8"], fontsize=11)
ax.set_yticks(range(-3, 9)); ax.set_yticklabels(["−3", "−2", "−1", "", "1", "2", "3", "4", "5", "6", "7", "8"], fontsize=11)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for (x, y, ad, ha) in ((-2, 1, "A", "right"), (7, -2, "B", "left"), (4, 7, "C", "left")):
    nokta(ax, x, y, renk=YESIL)
    ax.text(x + (0.25 if ha == "left" else -0.25), y + 0.3, ad, color=YESIL, fontsize=13, ha=ha, bbox=kutu)
nokta(ax, 0, -2, renk=SARI)
ax.text(0.25, -1.7, "Bank", color=SARI, fontsize=12, ha="left", bbox=kutu)
kaydet(fig, __file__)
