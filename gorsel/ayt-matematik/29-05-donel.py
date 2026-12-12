import sys; sys.path.insert(0, "tools")
from cizim import *

# Yarım daire, çapı (dikey eksen) etrafında 360° döndürülüyor: küre oluşur.
R, E = 3.0, 0.7
fig, ax = sekil(5.6, 4.8); ax.set_aspect("equal"); ax.axis("off")
# küre hayaleti
ax.add_patch(patches.Circle((0, 0), R, facecolor="none", edgecolor=SOLUK, lw=1.3, ls="--"))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=SOLUK, lw=1.2, ls="--"))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=0, theta2=180, color=SOLUK, lw=1.0, ls=":"))
# dönen yarım daire (sağ yarı)
ax.add_patch(patches.Wedge((0, 0), R, -90, 90, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2, zorder=3))
# eksen
ax.annotate("", xy=(0, R + 1.5), xytext=(0, -R - 0.8), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4), zorder=4)
ax.text(0.2, R + 1.35, "dönme ekseni (çap)", fontsize=12, va="bottom")
ax.add_patch(patches.FancyArrowPatch((0.9, R + 0.85), (-0.9, R + 0.85), connectionstyle="arc3,rad=0.35",
             arrowstyle="-|>", mutation_scale=14, color=KIRMIZI, lw=1.5))
ax.text(-1.1, R + 1.1, "360°", color=KIRMIZI, fontsize=12, ha="right")
ax.plot([0, R], [0, 0], color=KIRMIZI, lw=1.8, zorder=4)
ax.text(R / 2, 0.12, "r", ha="center", va="bottom", fontsize=15, color=KIRMIZI, zorder=5)
nokta(ax, 0, 0)
ax.text(-0.15, 0.1, "O", ha="right", va="bottom", fontsize=14)
ax.set_xlim(-R - 0.4, R + 2.2); ax.set_ylim(-R - 1.0, R + 1.9)
kaydet(fig, __file__)
