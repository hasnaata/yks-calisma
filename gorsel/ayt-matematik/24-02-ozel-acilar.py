import sys; sys.path.insert(0, "tools")
from cizim import *

# A(3, 1); R90 = (−1, 3), R180 = (−3, −1), R270 = (1, −3).
fig, ax = sekil(5.2, 5.2)
eksenler(ax, x=(-4.6, 4.6), y=(-4.2, 4.2))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 5)); ax.set_xticklabels([])
ax.set_yticks(range(-4, 5)); ax.set_yticklabels([])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
pts = [((3, 1), "A(3, 1)", MAVI, (0.15, 0.2), "left"),
       ((-1, 3), "R₉₀° → (−1, 3)", YESIL, (0.15, 0.25), "left"),
       ((-3, -1), "R₁₈₀° → (−3, −1)", KIRMIZI, (-0.1, -0.55), "left"),
       ((1, -3), "R₂₇₀° → (1, −3)", SARI, (0.18, -0.1), "left")]
for (x, y), ad, renk, (dx, dy), ha in pts:
    ax.plot([0, x], [0, y], "--", color=renk, lw=1.5)
    nokta(ax, x, y, renk=renk)
    ax.text(x + dx, y + dy, ad, color=renk, fontsize=12, ha=ha, bbox=kutu)
ax.add_patch(patches.Arc((0, 0), 1.3, 1.3, theta1=np.degrees(np.arctan2(1, 3)), theta2=np.degrees(np.arctan2(3, -1)), color=YESIL, lw=1.6))
ax.text(0.5, 0.85, "90°", color=YESIL, fontsize=11, bbox=kutu)
kaydet(fig, __file__)
