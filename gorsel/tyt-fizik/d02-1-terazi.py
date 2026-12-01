import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(5.6, 3.2); ax.axis("off"); ax.set_aspect("equal")
# ayak ve kol
ax.add_patch(patches.Polygon([(-0.7, 0), (0.7, 0), (0, 1.8)], closed=True, facecolor=CIZGI, edgecolor=SOLUK, lw=1.5))
ax.plot([-3.4, 3.4], [1.8, 1.8], color=YAZI, lw=3)
ax.plot(0, 1.8, "o", color=YAZI, markersize=7)
for xc in (-3.2, 3.2):
    ax.plot([xc, xc], [1.8, 2.2], color=YAZI, lw=2.5)
    ax.plot([xc - 1.25, xc + 1.25], [2.2, 2.2], color=YAZI, lw=3.5)
# sol kefe: 2 büyük K küpü (kenar 2 cm)
for x0 in (-4.2, -3.1):
    ax.add_patch(patches.Rectangle((x0, 2.27), 0.9, 0.9, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
    ax.text(x0 + 0.45, 2.72, "K", ha="center", va="center", color=MAVI, fontsize=13, fontweight="bold")
# sağ kefe: 3 küçük L küpü (kenar 1 cm)
for x0 in (2.35, 2.98, 3.61):
    ax.add_patch(patches.Rectangle((x0, 2.27), 0.45, 0.45, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8))
    ax.text(x0 + 0.225, 2.495, "L", ha="center", va="center", color=SARI, fontsize=10, fontweight="bold")
ax.text(-3.2, 1.25, "K: kenarı 2 cm", ha="center", color=MAVI, fontsize=12)
ax.text(3.2, 1.25, "L: kenarı 1 cm", ha="center", color=SARI, fontsize=12)
ax.set_xlim(-4.8, 4.8); ax.set_ylim(-0.2, 3.4)
kaydet(fig, __file__)
