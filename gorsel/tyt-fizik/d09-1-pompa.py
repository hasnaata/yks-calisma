import sys; sys.path.insert(0, "tools")
from cizim import *

# Güneş paneli -> pompa -> 5 m yukarıdaki depo.
fig, ax = sekil(5.6, 3.6); ax.set_aspect("equal"); ax.axis("off")
ax.plot([-0.5, 9.5], [0, 0], color=SOLUK, lw=2)
# panel
ax.add_patch(patches.Polygon([(0, 1.0), (2.2, 2.4), (2.6, 1.9), (0.4, 0.5)], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
ax.plot([1.3, 1.3], [0, 1.3], color=SOLUK, lw=2)
ax.text(1.3, -0.45, "Güneş paneli", ha="center", va="top", fontsize=11)
for x0 in (0.3, 1.0, 1.7):
    ax.annotate("", xy=(x0 + 0.5, 1.8 + (x0 - 0.3) * 0.55), xytext=(x0 - 0.3, 3.4), arrowprops=dict(arrowstyle="->", color=SARI, lw=1.4))
# kablo
ax.plot([2.3, 4.0, 4.0], [1.0, 1.0, 0.8], color=YAZI, lw=1.2, ls=":")
# pompa
ax.add_patch(patches.Rectangle((3.5, 0), 1.0, 0.8, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.text(4.0, -0.45, "Pompa", ha="center", va="top", fontsize=11)
# kuyu suyu
ax.add_patch(patches.Rectangle((5.0, -1.0), 1.0, 1.0, facecolor=MAVI_ACIK, edgecolor=SOLUK, lw=1.2))
ax.plot([4.5, 5.5, 5.5], [0.4, 0.4, -0.6], color=MAVI, lw=2)
# boru ve depo
ax.plot([4.0, 4.0, 7.4, 7.4], [0.8, 1.2, 1.2, 5.3], color=MAVI, lw=2)
ax.plot([7.4, 7.4], [5.3, 5.6], color=MAVI, lw=2)
ax.add_patch(patches.Rectangle((7.0, 5.0), 2.0, 1.3, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6))
ax.text(8.0, 6.55, "Depo", ha="center", va="bottom", fontsize=11)
ax.plot([9.0, 9.0], [0, 5.0], color=SOLUK, lw=2)
ax.annotate("", xy=(9.6, 0), xytext=(9.6, 5.0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(9.8, 2.5, "5 m", ha="left", va="center", fontsize=12)
ax.set_xlim(-0.6, 10.8); ax.set_ylim(-1.3, 7.1)
kaydet(fig, __file__)
