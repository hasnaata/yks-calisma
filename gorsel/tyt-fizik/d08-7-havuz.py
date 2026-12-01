import sys; sys.path.insert(0, "tools")
from cizim import *

# Havuz kesiti: su derinliği 1,6 m, dipte taş; yüzeyden 2,4 m yukarıda kuş; su içinde, kuşun altında balık.
fig, ax = sekil(5.0, 4.4); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((0, -1.6), 4.0, 1.6, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 0, 4.0, 4.0], [0.3, -1.6, -1.6, 0.3], color=SOLUK, lw=2.5)
ax.plot([0, 4.0], [0, 0], color=MAVI, lw=1.5)
# taş
ax.add_patch(patches.Ellipse((1.0, -1.5), 0.45, 0.2, facecolor=SOLUK, edgecolor=YAZI))
ax.text(1.0, -1.25, "taş", ha="center", va="bottom", fontsize=11)
ax.annotate("", xy=(0.3, -1.6), xytext=(0.3, 0), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(0.38, -0.8, "1,6 m", ha="left", va="center", fontsize=11)
# kuş ve balık
ax.plot(3.0, 2.4, marker=(3, 0, 0), color=KIRMIZI, markersize=12)
ax.text(3.18, 2.4, "kuş", ha="left", va="center", fontsize=11, color=KIRMIZI)
ax.annotate("", xy=(2.75, 0), xytext=(2.75, 2.4), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(2.67, 1.2, "2,4 m", ha="right", va="center", fontsize=11)
ax.add_patch(patches.Ellipse((3.0, -0.9), 0.55, 0.22, facecolor=SARI_ACIK, edgecolor=SARI))
ax.text(3.0, -1.15, "balık", ha="center", va="top", fontsize=11, color=SARI)
# göz
ax.plot(1.0, 1.4, "o", color=YAZI, markersize=5); ax.text(1.12, 1.4, "göz", ha="left", va="center", fontsize=11)
ax.plot([1.0, 1.0], [1.3, 0.05], color=SOLUK, ls=":", lw=1.2)
ax.text(4.08, 0.0, "su yüzeyi", ha="left", va="center", fontsize=10, color=MAVI)
ax.set_xlim(-0.2, 5.3); ax.set_ylim(-1.8, 2.8)
kaydet(fig, __file__)
