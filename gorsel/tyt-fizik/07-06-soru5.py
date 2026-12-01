import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 5: sayfaya doğru akım taşıyan tel (üstten), sağında P noktasında pusula
fig, ax = sekil(4.6, 3.0); ax.axis("off"); ax.set_aspect("equal")
r = 0.3
ax.add_patch(patches.Circle((0, 0), r, facecolor="white", edgecolor=YAZI, lw=2, zorder=5))
dd = r / np.sqrt(2)
ax.plot([-dd, dd], [-dd, dd], color=YAZI, lw=2, zorder=6); ax.plot([-dd, dd], [dd, -dd], color=YAZI, lw=2, zorder=6)
ax.text(0, 0.55, "i", ha="center", fontsize=14, style="italic"); ax.text(0, -0.8, "tel", ha="center", fontsize=12)
ax.add_patch(patches.Circle((2.6, 0), 0.55, facecolor="white", edgecolor=SOLUK, lw=1.4))
ax.plot(2.6, 0, "o", color=YAZI, markersize=4)
ax.text(2.6, -0.95, "pusula (P)", ha="center", fontsize=12)
ax.annotate("", xy=(2.0, -1.55), xytext=(0.0, -1.55), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(1.0, -1.95, "d", ha="center", fontsize=13, color=SOLUK)
# yön oku: sayfa düzleminde yukarı
ax.annotate("", xy=(4.0, 0.9), xytext=(4.0, -0.2), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4))
ax.text(4.0, 1.05, "yukarı", ha="center", fontsize=11, color=SOLUK)
ax.set_xlim(-0.8, 4.6); ax.set_ylim(-2.2, 1.4)
kaydet(fig, __file__)
