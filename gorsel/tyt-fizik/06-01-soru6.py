import sys; sys.path.insert(0, "tools")
from cizim import *

def ayak(ax, x, y0, y1):
    ax.plot([x, x], [y0, y1], color=SOLUK, lw=3); ax.plot([x - 0.35, x + 0.35], [y0, y0], color=SOLUK, lw=3)

fig, ax = sekil(5.0, 2.6)
ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(patches.Circle((1.0, 1.0), 0.5, facecolor="white", edgecolor=YAZI, lw=2))
ax.add_patch(patches.Circle((2.4, 1.0), 0.9, facecolor="white", edgecolor=YAZI, lw=2))
ayak(ax, 1.0, -0.4, 0.5); ayak(ax, 2.4, -0.4, 0.1)
ax.text(1.0, -0.75, "X", ha="center", fontsize=13, fontweight="bold")
ax.text(2.4, -0.75, "Y", ha="center", fontsize=13, fontweight="bold")
ax.plot([3.9, 5.3], [1.0, 1.6], color=KIRMIZI, lw=10, solid_capstyle="round")
for t in np.linspace(0.12, 0.88, 4):
    ax.text(3.9 + 1.4 * t, 1.0 + 0.6 * t, "+", ha="center", va="center", fontsize=11, fontweight="bold", color="white")
ax.text(4.6, 0.55, "+ yüklü çubuk", ha="center", fontsize=11, color=SOLUK)
ax.set_xlim(0.2, 5.6); ax.set_ylim(-1.0, 2.1)
kaydet(fig, __file__)
