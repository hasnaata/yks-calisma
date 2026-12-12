import sys; sys.path.insert(0, "tools")
from cizim import *

# Harita: E(−3, −2) ev, S(1, 1) okul, P(3, 6) park. |ES| = 5, |EP| = 10 birim.
fig, ax = sekil(4.8, 5.4)
eksenler(ax, x=(-4.6, 4.6), y=(-3.4, 7.4))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 5)); ax.set_xticklabels(["−4", "−3", "−2", "−1", "", "1", "2", "3", "4"])
ax.set_yticks(range(-3, 8)); ax.set_yticklabels(["−3", "−2", "−1", "", "1", "2", "3", "4", "5", "6", "7"])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
nokta(ax, -3, -2, renk=MAVI); nokta(ax, 1, 1, renk=YESIL); nokta(ax, 3, 6, renk=KIRMIZI)
ax.text(-3.1, -1.6, "Ev", color=MAVI, fontsize=13, ha="right", bbox=kutu)
ax.text(1.2, 1.25, "Okul", color=YESIL, fontsize=13, ha="left", bbox=kutu)
ax.text(2.9, 6.35, "Park", color=KIRMIZI, fontsize=13, ha="right", bbox=kutu)
kaydet(fig, __file__)
