import sys; sys.path.insert(0, "tools")
from cizim import *

R, W, rb = 1.2, 0.16, 0.26
fig, ax = sekil(3.6, 3.4)
ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(patches.Wedge((0, 0), R, 105, 75 + 360, width=W, facecolor=CIZGI, edgecolor=SOLUK, lw=1.2))
ax.plot([-0.9, 0.9], [1.95, 1.95], color=SOLUK, lw=3)
ax.plot([0, 0], [1.95, -0.1 + rb], color=SOLUK, lw=1)
ax.text(0.08, 1.55, "ipek ip", fontsize=10.5, color=SOLUK)
ax.add_patch(patches.Circle((0, -0.1), rb, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.6))
ax.text(0.38, -0.1, "K", fontsize=13, va="center")
ax.text(R + 0.12, -0.75, "L", fontsize=13)
ax.add_patch(patches.Rectangle((-0.1, -R - 0.9), 0.2, 0.9, facecolor=CIZGI, edgecolor=SOLUK, lw=1))
ax.set_xlim(-1.6, 1.8); ax.set_ylim(-2.2, 2.1)
kaydet(fig, __file__)
