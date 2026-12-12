import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC: A(1, 1), B(4, 1), C(1, 3). Orijin etrafında 90° -> A'(−1, 1), B'(−1, 4), C'(−3, 1).
# Sonra 4 birim aşağı -> A''(−1, −3), B''(−1, 0), C''(−3, −3).
fig, ax = sekil(5.6, 5.0)
eksenler(ax, x=(-4.4, 5.4), y=(-4.2, 5.2))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 6)); ax.set_xticklabels(["", "", "", "", "", "1", "", "", "4", ""])
ax.set_yticks(range(-4, 6)); ax.set_yticklabels(["", "", "", "", "", "1", "", "3", "", ""])
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
def ucgen(P, renk, dolgu, ls="-"):
    ax.add_patch(patches.Polygon(P, closed=True, facecolor=dolgu, edgecolor=renk, lw=2, ls=ls, zorder=3))
ucgen([(1, 1), (4, 1), (1, 3)], MAVI, MAVI_ACIK)
ucgen([(-1, 1), (-1, 4), (-3, 1)], SOLUK, "none", "--")
ucgen([(-1, -3), (-1, 0), (-3, -3)], YESIL, YESIL_ACIK)
for (x, y, t, dx, dy, r) in [(1, 1, "A", 0.1, -0.45, MAVI), (4, 1, "B", 0.1, -0.45, MAVI), (1, 3, "C", 0.12, 0.08, MAVI),
                             (-1, 1, "A'", -0.62, -0.5, SOLUK), (-1, 4, "B'", 0.12, 0.0, SOLUK), (-3, 1, "C'", -0.6, 0.05, SOLUK),
                             (-1, -3, "A''", 0.12, -0.3, YESIL), (-1, 0, "B''", 0.15, 0.1, YESIL), (-3, -3, "C''", -0.75, -0.4, YESIL)]:
    ax.text(x + dx, y + dy, t, color=r, fontsize=12, fontweight="bold", zorder=6, bbox=kutu)
ax.add_patch(patches.FancyArrowPatch((1.6, 3.3), (-1.7, 3.3), connectionstyle="arc3,rad=0.45", arrowstyle="-|>", mutation_scale=14, color=KIRMIZI, lw=1.6, ls="--", zorder=5))
ax.text(0.9, 4.45, "O etrafında 90°", color=KIRMIZI, fontsize=11, bbox=kutu)
ax.annotate("", xy=(-2.2, -2.2), xytext=(-2.2, 1.2), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.8))
ax.text(-4.35, -1.0, "4 birim\naşağı", color=SARI, fontsize=11, bbox=kutu)
ax.text(-0.25, -0.45, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
