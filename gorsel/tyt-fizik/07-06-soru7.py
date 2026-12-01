import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 7: X (i) ve Y (2i) telleri, ikisinde de akım sayfadan dışarı; O orta nokta
def disari(ax, x, y, r=0.3):
    ax.add_patch(patches.Circle((x, y), r, facecolor="white", edgecolor=YAZI, lw=2, zorder=5)); ax.plot(x, y, "o", color=YAZI, markersize=5, zorder=6)
fig, ax = sekil(5.4, 2.6); ax.axis("off"); ax.set_aspect("equal")
disari(ax, 0, 0); disari(ax, 6, 0)
ax.text(0, 0.55, "i", ha="center", fontsize=14, style="italic"); ax.text(6, 0.55, "2i", ha="center", fontsize=14, style="italic")
ax.text(0, -0.8, "X", ha="center", fontsize=14); ax.text(6, -0.8, "Y", ha="center", fontsize=14)
nokta(ax, 3, 0, ""); ax.text(3, 0.35, "O", ha="center", fontsize=14)
for x0, x1 in ((0.35, 2.9), (3.1, 5.65)):
    ax.annotate("", xy=(x1, -1.15), xytext=(x0, -1.15), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text((x0 + x1) / 2, -1.55, "d", ha="center", fontsize=13, color=SOLUK)
ax.annotate("", xy=(7.4, 0.9), xytext=(7.4, -0.3), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.4))
ax.text(7.4, 1.05, "yukarı", ha="center", fontsize=11, color=SOLUK)
ax.set_xlim(-0.7, 8.0); ax.set_ylim(-1.9, 1.4)
kaydet(fig, __file__)
