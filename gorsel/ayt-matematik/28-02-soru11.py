import sys; sys.path.insert(0, "tools")
from cizim import *

# [AB] çaplı büyük yarım daire (|AB| = 12) içinde [AC] ve [CB] çaplı iki yarım daire (|AC| = |CB| = 6). Boyalı: büyükten iki küçük çıkınca kalan.
fig, ax = sekil(5, 3)
ax.add_patch(patches.Wedge((6, 0), 6, 0, 180, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
for c in (3, 9):
    ax.add_patch(patches.Wedge((c, 0), 3, 0, 180, facecolor="white", edgecolor=MAVI, lw=2))
ax.plot([0, 12], [0, 0], color=MAVI, lw=2)
for x, ad in [(0, "A"), (6, "C"), (12, "B")]:
    nokta(ax, x, 0); ax.text(x, -0.45, ad, ha="center", va="top", fontsize=13)
ax.text(3, -1.5, "6", ha="center", va="top", fontsize=12, color=SOLUK)
ax.text(9, -1.5, "6", ha="center", va="top", fontsize=12, color=SOLUK)
ax.set_xlim(-0.8, 12.8); ax.set_ylim(-2.4, 6.5); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
