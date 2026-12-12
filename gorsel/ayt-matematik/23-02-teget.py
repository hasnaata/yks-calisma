import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: M(−3, 2) merkezli çember y eksenine teğet, r = |a| = 3.
# Sağ: M(4, −3) merkezli çember x eksenine teğet, r = |b| = 3.
fig, ax = sekil(6.0, 5.0)
eksenler(ax, x=(-6.8, 7.8), y=(-6.8, 5.6))
ax.set_aspect("equal")
ax.set_xticks(range(-6, 8)); ax.set_xticklabels([""] * 14)
ax.set_yticks(range(-6, 6)); ax.set_yticklabels([""] * 12)
t = np.linspace(0, 2 * np.pi, 400)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
# y eksenine teğet
ax.plot(-3 + 3 * np.cos(t), 2 + 3 * np.sin(t), color=MAVI)
ax.plot([-3, 0], [2, 2], color=KIRMIZI, lw=2.4)
nokta(ax, -3, 2, "M(−3, 2)", dx=-1.5, dy=-0.75, renk=MAVI)
nokta(ax, 0, 2, "(0, 2)", dx=0.2, dy=0.2, renk=KIRMIZI)
ax.text(-1.85, 2.3, "r = |a| = 3", color=KIRMIZI, ha="center", fontsize=11.5, bbox=kutu)
# x eksenine teğet
ax.plot(4 + 3 * np.cos(t), -3 + 3 * np.sin(t), color=YESIL)
ax.plot([4, 4], [-3, 0], color=KIRMIZI, lw=2.4)
nokta(ax, 4, -3, "M(4, −3)", dx=0.2, dy=-0.75, renk=YESIL)
nokta(ax, 4, 0, "(4, 0)", dx=0.2, dy=0.25, renk=KIRMIZI)
ax.text(4.2, -1.6, "r = |b| = 3", color=KIRMIZI, ha="left", fontsize=11.5, bbox=kutu)
kaydet(fig, __file__)
