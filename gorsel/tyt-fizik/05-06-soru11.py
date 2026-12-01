import sys; sys.path.insert(0, "tools")
from cizim import *

# Özdeş cam kaplar, eşit hacimde X, Y, Z sıvıları, özdeş kılcal borular. Isıtıldıktan sonraki seviyeler.
fig, ax = sekil(5.6, 3.6)
ax.axis("off"); ax.set_aspect("equal")
ilk = 1.6; son = {"X": 3.4, "Y": 2.2, "Z": 2.8}
for i, ad in enumerate(["X", "Y", "Z"]):
    x = i * 2.2
    ax.add_patch(patches.Circle((x, 0), 0.75, facecolor=MAVI_ACIK, edgecolor=SOLUK, lw=1.6, zorder=2))
    ax.add_patch(patches.Rectangle((x - 0.08, 0.7), 0.16, 3.1, facecolor="white", edgecolor=SOLUK, lw=1.2, zorder=1))
    ax.add_patch(patches.Rectangle((x - 0.08, 0.7), 0.16, son[ad] - 0.7, facecolor=MAVI, edgecolor="none", zorder=3))
    ax.text(x, -1.15, ad, ha="center", fontsize=14, fontweight="bold")
ax.plot([-0.6, 5.0], [ilk, ilk], "--", color=KIRMIZI, lw=1.2, zorder=4)
ax.text(5.05, ilk, "ilk seviye", color=KIRMIZI, fontsize=10.5, va="center")
ax.set_xlim(-1, 6.3); ax.set_ylim(-1.4, 4.0)
kaydet(fig, __file__)
