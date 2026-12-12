import sys; sys.path.insert(0, "tools")
from cizim import *

# Nehir x ekseni boyunca; A(1, 3), B(7, 5).
fig, ax = sekil(5.4, 3.4)
eksenler(ax, x=(-0.8, 8.4), y=(-1.2, 6.0))
ax.set_aspect("equal")
ax.set_xticks(range(0, 9)); ax.set_xticklabels(["", "1", "", "", "", "", "", "7", ""])
ax.set_yticks(range(0, 6)); ax.set_yticklabels(["", "", "", "3", "", "5"])
ax.fill_between([-0.8, 8.4], -0.5, 0, color=MAVI_ACIK, zorder=0)
ax.text(5.6, -0.95, "nehir kıyısı (x ekseni)", color=MAVI, fontsize=11, ha="center")
nokta(ax, 1, 3, renk=KIRMIZI); ax.text(1.2, 3.2, "A(1, 3)", color=KIRMIZI, fontsize=12)
nokta(ax, 7, 5, renk=YESIL); ax.text(6.8, 5.25, "B(7, 5)", color=YESIL, fontsize=12, ha="right")
ax.text(-0.2, -0.45, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
