import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(5.6, 2.8); ax.axis("off"); ax.set_aspect("equal")
for x0, ad in ((0, "K"), (5, "L")):
    ax.add_patch(patches.Rectangle((x0, 0), 3, 1, facecolor="#e7c9a4", edgecolor=SARI, lw=1.5))
    ax.add_patch(patches.Ellipse((x0 + (2.6 if ad == "K" else 0.4), 0.5), 0.35, 0.6, facecolor=YAZI))
    xc = x0 + 1.5
    ax.plot([xc, xc], [1, 1.5], color=SOLUK, lw=4)
    ax.plot([xc - 0.35, xc - 0.35, xc + 0.35, xc + 0.35], [3.0, 1.5, 1.5, 3.0], color=SOLUK, lw=4, solid_joinstyle="round")
    ax.text(xc, -0.55, ad, ha="center", fontsize=14, fontweight="bold")
ax.set_xlim(-0.3, 8.3); ax.set_ylim(-0.9, 3.3)
kaydet(fig, __file__)
