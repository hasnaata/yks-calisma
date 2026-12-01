import sys; sys.path.insert(0, "tools")
from cizim import *

# Noktasal kaynak (0,0); 20 cm'lik cisim 50 cm'de; perde 150 cm'de. Gölge: 20·150/50 = 60 cm. Birimler cm.
fig, ax = sekil(6.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
# ışık alan bölge (açık sarı) ve gölge konisi (gri)
ax.add_patch(patches.Polygon([(0, 0), (150, 45), (150, -45)], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([(50, 10), (150, 30), (150, -30), (50, -10)], closed=True, facecolor="#9a9a9a", edgecolor="none", zorder=1))
for y in (30, -30):
    ax.plot([0, 150], [0, y], color="#e0a800", lw=1.6, zorder=2)
ax.plot([50, 50], [-10, 10], color=YAZI, lw=6, solid_capstyle="butt", zorder=3)
ax.plot([150, 150], [-45, 45], color=SOLUK, lw=3, zorder=3)
ax.plot([150, 150], [-30, 30], color="#2b2b2b", lw=7, solid_capstyle="butt", zorder=4)
ax.plot(0, 0, "o", color="#f2b600", markersize=13, markeredgecolor=SARI, zorder=5)
ax.text(0, 8, "kaynak", ha="center", va="bottom", fontsize=12)
ax.text(50, 13, "cisim", ha="center", va="bottom", fontsize=12)
ax.text(42, 0, "20 cm", ha="right", va="center", fontsize=12, color=MAVI)
ax.text(150, 49, "perde", ha="center", va="bottom", fontsize=12)
ax.text(156, 0, "tam gölge\n60 cm", ha="left", va="center", fontsize=12, color=YAZI)
# ölçü okları
def olcu(x1, x2, y, yazi):
    ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.3))
    ax.text((x1 + x2) / 2, y - 2, yazi, ha="center", va="top", fontsize=12, color=MAVI)
olcu(0, 50, -40, "50 cm")
olcu(0, 150, -55, "150 cm")
ax.set_xlim(-8, 190); ax.set_ylim(-66, 58)
kaydet(fig, __file__)
