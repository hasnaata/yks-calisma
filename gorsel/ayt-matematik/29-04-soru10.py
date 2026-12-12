import sys; sys.path.insert(0, "tools")
from cizim import *

# İkizkenar ABC üçgeni: |AB| = |AC| = 5, |BC| = 8. BC kenarı etrafında 360° döndürülüyor.
B, C, A = (0, 0), (8, 0), (4, 3)
fig, ax = sekil(5.4, 3.0); ax.set_aspect("equal"); ax.axis("off")
ax.fill([B[0], A[0], C[0]], [0, A[1], 0], facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2, zorder=3)
ax.annotate("", xy=(C[0] + 1.6, 0), xytext=(B[0] - 1.2, 0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4), zorder=4)
nokta(ax, *A, "A", dx=-0.15, dy=0.2); nokta(ax, *B, "B", dx=-0.45, dy=0.2); nokta(ax, *C, "C", dx=0.1, dy=0.2)
ax.text(1.8, 1.7, "5", ha="right", va="bottom", fontsize=13)
ax.text(6.2, 1.7, "5", ha="left", va="bottom", fontsize=13)
ax.text(4, -0.25, "8", ha="center", va="top", fontsize=13)
ax.text(C[0] + 1.6, -0.3, "dönme ekseni", ha="right", va="top", fontsize=11.5, color=SOLUK)
ax.set_xlim(-1.4, C[0] + 1.8); ax.set_ylim(-1.0, 3.7)
kaydet(fig, __file__)
