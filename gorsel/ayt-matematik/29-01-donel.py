import sys; sys.path.insert(0, "tools")
from cizim import *

# 3 x 5 dikdörtgen, 5 birimlik kenarı (y ekseni üzerinde) etrafında 360° döndürülüyor: r = 3, h = 5.
R, H, E = 3, 5, 0.75
fig, ax = sekil(5.6, 4.8); ax.set_aspect("equal"); ax.axis("off")
# silindir hayaleti
ax.add_patch(patches.Ellipse((0, H), 2 * R, 2 * E, facecolor="none", edgecolor=SOLUK, lw=1.3, ls="--"))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=180, theta2=360, color=SOLUK, lw=1.3, ls="--"))
ax.add_patch(patches.Arc((0, 0), 2 * R, 2 * E, theta1=0, theta2=180, color=SOLUK, lw=1.0, ls=":"))
ax.plot([-R, -R], [0, H], color=SOLUK, lw=1.3, ls="--")
# dönen dikdörtgen
ax.add_patch(patches.Rectangle((0, 0), R, H, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2, zorder=3))
# eksen
ax.annotate("", xy=(0, H + 1.6), xytext=(0, -0.9), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4))
ax.text(0.2, H + 1.45, "dönme ekseni", fontsize=12, va="bottom")
# dönme oku
ax.add_patch(patches.FancyArrowPatch((0.9, H + 0.95), (-0.9, H + 0.95), connectionstyle="arc3,rad=0.35",
             arrowstyle="-|>", mutation_scale=14, color=KIRMIZI, lw=1.5))
ax.text(-1.1, H + 1.2, "360°", color=KIRMIZI, fontsize=12, ha="right")
ax.text(R / 2, -0.25, "3 = r", ha="center", va="top", fontsize=13, color=MAVI)
ax.text(R + 0.15, H / 2, "5 = h", ha="left", va="center", fontsize=13, color=MAVI)
ax.set_xlim(-R - 0.3, R + 1.6); ax.set_ylim(-1.0, H + 2.0)
kaydet(fig, __file__)
