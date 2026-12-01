import sys; sys.path.insert(0, "tools")
from cizim import *

# İki yüzü eşit aydınlanan perde: K (20 cd) ile L (80 cd) arası 3 m, perde K'den 1 m uzakta.
fig, ax = sekil(5.8, 2.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([0, 3], [0, 0], color=CIZGI, lw=1, ls=":")
for x, ad in ((0, "K\n20 cd"), (3, "L\n80 cd")):
    ax.plot(x, 0, "o", color=SARI, markersize=13, zorder=5)
    ax.text(x, -0.3, ad, ha="center", va="top", fontsize=11)
ax.plot([1, 1], [-0.8, 0.8], color=MAVI, lw=4)
ax.text(1, 0.95, "perde", ha="center", va="bottom", fontsize=11, color=MAVI)
ax.annotate("", xy=(1, -1.25), xytext=(0, -1.25), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.annotate("", xy=(3, -1.25), xytext=(1, -1.25), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.2))
ax.text(0.5, -1.38, "x", ha="center", va="top", fontsize=12, style="italic")
ax.text(2, -1.38, "3 − x", ha="center", va="top", fontsize=12, style="italic")
ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.9, 1.3)
kaydet(fig, __file__)
