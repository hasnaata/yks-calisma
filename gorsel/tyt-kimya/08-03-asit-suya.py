import sys; sys.path.insert(0, "tools")
from cizim import *

# Seyreltme güvenliği: derişik asit suya azar azar eklenir; asidin üzerine su dökülmez.
fig, ax = sekil(6.2, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ASIT, SU = "#f3c9c4", "#cfe0f7"

def beher(x0, sivi, etiket):
    ax.add_patch(patches.Rectangle((x0, 0), 1.8, 1.0, fc=sivi, ec="none", zorder=1))
    ax.plot([x0, x0, x0 + 1.8, x0 + 1.8], [2.0, 0, 0, 2.0], color=SOLUK, lw=2, zorder=3)
    ax.text(x0 + 0.9, 0.5, etiket, ha="center", va="center", fontsize=12, zorder=4)

def tup(x, y, sivi, etiket):
    # eğik tutulan küçük kap, ağzı sağ altta
    t = patches.FancyBboxPatch((x, y), 0.9, 0.42, boxstyle="round,pad=0.02,rounding_size=0.1", fc=sivi, ec=SOLUK, lw=1.6,
                               transform=matplotlib.transforms.Affine2D().rotate_deg_around(x, y, -30) + ax.transData, zorder=3)
    ax.add_patch(t)
    ax.text(x - 0.05, y + 0.1, etiket, ha="right", va="center", fontsize=11.5)

# Doğru
beher(0.4, SU, "su")
tup(0.55, 2.75, ASIT, "derişik asit")
for k in range(4):
    ax.plot(1.42, 2.15 - k * 0.27, "o", color="#d0342c", markersize=4.5, zorder=4)
ax.text(1.3, -0.45, "DOĞRU", ha="center", va="top", fontsize=13.5, fontweight="bold", color=YESIL)
ax.text(1.3, -0.95, "asidi suya azar azar ekle", ha="center", va="top", fontsize=11.5)
# Yanlış
beher(4.0, ASIT, "derişik asit")
tup(4.15, 2.75, SU, "su")
ax.plot([5.02, 5.02], [2.2, 1.05], color=MAVI, lw=3, zorder=4)
for dx, dy in [(-0.5, 0.55), (-0.25, 0.75), (0.3, 0.7), (0.55, 0.5)]:
    ax.plot(5.02 + dx, 1.1 + dy, "o", color="#d0342c", markersize=4, zorder=4)
ax.text(5.65, 2.25, "sıçrar,\nısınır", ha="left", va="center", fontsize=11, color=KIRMIZI)
ax.text(4.9, -0.45, "YANLIŞ", ha="center", va="top", fontsize=13.5, fontweight="bold", color=KIRMIZI)
ax.text(4.9, -0.95, "asidin üstüne su dökme", ha="center", va="top", fontsize=11.5)
ax.set_xlim(-0.6, 6.6); ax.set_ylim(-1.5, 3.7)
kaydet(fig, __file__)
