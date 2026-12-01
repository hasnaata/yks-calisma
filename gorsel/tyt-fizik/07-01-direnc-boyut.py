import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.0, 4.6)
ax.axis("off"); ax.set_aspect("equal")
def tel(x, y, boy, kalin, renk, dolgu, sag):
    ax.add_patch(patches.Rectangle((x, y - kalin / 2), boy, kalin, facecolor=dolgu, edgecolor=renk, lw=1.8))
    ax.text(x + boy + 0.2, y, sag, va="center", fontsize=12)
# boy karşılaştırması (ölçekli: L = 1,6 birim)
L = 1.6
ax.text(0.2, 4.3, "Aynı madde, aynı kesit (A)", fontsize=12, fontweight="bold")
tel(0.2, 3.6, L, 0.3, MAVI, MAVI_ACIK, "boy L   →  direnç R")
tel(0.2, 2.8, 2 * L, 0.3, MAVI, MAVI_ACIK, "boy 2L  →  2R")
# kesit karşılaştırması
ax.text(0.2, 1.75, "Aynı madde, aynı boy (L)", fontsize=12, fontweight="bold")
tel(0.2, 1.05, 2 * L, 0.3, YESIL, YESIL_ACIK, "kesit A   →  R")
tel(0.2, 0.15, 2 * L, 0.6, YESIL, YESIL_ACIK, "kesit 2A  →  R/2")
ax.set_xlim(0.0, 6.4); ax.set_ylim(-0.35, 4.6)
kaydet(fig, __file__)
