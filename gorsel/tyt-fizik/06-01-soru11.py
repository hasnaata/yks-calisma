import sys; sys.path.insert(0, "tools")
from cizim import *

def kure(ax, x, r, ad, yuk, renk, dolgu):
    ax.add_patch(patches.Circle((x, r + 0.8), r, facecolor=dolgu, edgecolor=renk, lw=2))
    ax.plot([x, x], [0, 0.8], color=SOLUK, lw=3); ax.plot([x - 0.35, x + 0.35], [0, 0], color=SOLUK, lw=3)
    ax.text(x, r + 0.8, yuk, ha="center", va="center", fontsize=13 if r > 0.7 else 12, color=renk, fontweight="bold")
    ax.text(x, -0.45, ad, ha="center", fontsize=13, fontweight="bold")

fig, ax = sekil(5.6, 2.9)
ax.axis("off"); ax.set_aspect("equal")
r = 0.6
kure(ax, 0.7, r, "K (r)", "+4q", KIRMIZI, KIRMIZI_ACIK)
kure(ax, 2.9, 2 * r, "L (2r)", "−8q", MAVI, MAVI_ACIK)
kure(ax, 6.0, 3 * r, "M (3r)", "+16q", KIRMIZI, KIRMIZI_ACIK)
ax.set_xlim(-0.1, 7.9); ax.set_ylim(-0.8, 4.5)
kaydet(fig, __file__)
