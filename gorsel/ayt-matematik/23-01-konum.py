import sys; sys.path.insert(0, "tools")
from cizim import *

# M(1, 1), r = 5. A(4, 5) üzerinde, B(3, −1) içinde, C(−4, 5) dışında.
fig, ax = sekil(5.0, 4.8)
eksenler(ax, x=(-5.6, 7.0), y=(-4.8, 7.2))
ax.set_aspect("equal")
ax.set_xticks(range(-5, 7)); ax.set_xticklabels([""] * 12)
ax.set_yticks(range(-4, 7)); ax.set_yticklabels([""] * 11)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.add_patch(patches.Circle((1, 1), 5, fill=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0.2))
ax.add_patch(patches.Circle((1, 1), 5, fill=False, edgecolor=MAVI, lw=2.2, zorder=3))
for p, renk in (((4, 5), MAVI), ((3, -1), YESIL), ((-4, 5), SARI)):
    ax.plot([1, p[0]], [1, p[1]], "--", color=renk, lw=1.5)
nokta(ax, 1, 1, renk=KIRMIZI)
nokta(ax, 4, 5, renk=MAVI); nokta(ax, 3, -1, renk=YESIL); nokta(ax, -4, 5, renk=SARI)
ax.text(0.8, 0.55, "M(1, 1)", color=KIRMIZI, fontsize=13, ha="right", va="top", bbox=kutu)
ax.text(4.2, 5.3, "A(4, 5)", color=MAVI, fontsize=13, ha="left", bbox=kutu)
ax.text(3.25, -1.3, "B(3, −1)", color=YESIL, fontsize=13, ha="left", va="top", bbox=kutu)
ax.text(-3.8, 5.3, "C(−4, 5)", color=SARI, fontsize=13, ha="left", bbox=kutu)
kaydet(fig, __file__)
