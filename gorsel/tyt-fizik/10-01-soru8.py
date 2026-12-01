import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: K ve L kaynakları arasında perde; K'ye 1 m, L'ye 2 m. Perdenin iki yüzü eşit aydınlanıyor.
fig, ax = sekil(5.8, 2.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([0, 3], [0, 0], color=CIZGI, lw=1, ls=":")
for x, ad in ((0, "K"), (3, "L")):
    ax.plot(x, 0, "o", color=SARI, markersize=13, zorder=5)
    ax.text(x, -0.3, ad, ha="center", va="top", fontsize=13)
ax.plot([1, 1], [-0.8, 0.8], color=MAVI, lw=4)
ax.text(1, 0.95, "perde", ha="center", va="bottom", fontsize=11, color=MAVI)
ax.annotate("", xy=(1, -1.2), xytext=(0, -1.2), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.annotate("", xy=(3, -1.2), xytext=(1, -1.2), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(0.5, -1.33, "1 m", ha="center", va="top", fontsize=12)
ax.text(2, -1.33, "2 m", ha="center", va="top", fontsize=12)
ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.8, 1.3)
kaydet(fig, __file__)
