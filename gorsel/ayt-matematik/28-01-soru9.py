import sys; sys.path.insert(0, "tools")
from cizim import *

# Pencere: 80 cm x 100 cm dikdörtgen, üstünde çapı 80 cm olan yarım daire.
fig, ax = sekil(3.4, 4.6)
ax.add_patch(patches.Rectangle((0, 0), 80, 100, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Wedge((40, 100), 40, 0, 180, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 0, 80, 80], [100, 0, 0, 100], color=MAVI, lw=2.6)
ax.add_patch(patches.Arc((40, 100), 80, 80, theta1=0, theta2=180, color=MAVI, lw=2.6))
ax.plot([0, 80], [100, 100], color=SOLUK, lw=1, ls=":")
ax.text(40, -5, "80 cm", ha="center", va="top", fontsize=13)
ax.text(85, 50, "100 cm", ha="left", va="center", fontsize=13)
ax.set_xlim(-8, 125); ax.set_ylim(-18, 145); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
