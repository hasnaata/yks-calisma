import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC dik üçgeni: A'da dik açı, |AB| = 15, |AC| = 20, |BC| = 25. BC hipotenüsü etrafında 360° döndürülüyor.
s = 0.2
B, C = (0, 0), (25 * s, 0)
A = (9 * s, 12 * s)
fig, ax = sekil(5.8, 4.2); ax.set_aspect("equal"); ax.axis("off")
ax.fill([B[0], A[0], C[0]], [0, A[1], 0], facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.2, zorder=3)
# dik açı işareti A'da
u1 = np.array(B) - np.array(A); u1 /= np.linalg.norm(u1); u2 = np.array(C) - np.array(A); u2 /= np.linalg.norm(u2)
q = 0.25; P = np.array(A)
ax.plot([P[0] + q * u1[0], P[0] + q * (u1[0] + u2[0]), P[0] + q * u2[0]], [P[1] + q * u1[1], P[1] + q * (u1[1] + u2[1]), P[1] + q * u2[1]], color=MAVI, lw=1.2, zorder=4)
# eksen
ax.annotate("", xy=(C[0] + 0.9, 0), xytext=(B[0] - 0.7, 0), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4), zorder=5)
nokta(ax, *A, "A", dx=-0.12, dy=0.15); nokta(ax, *B, "B", dx=-0.25, dy=0.15); nokta(ax, *C, "C", dx=0.05, dy=0.15)
ax.text((A[0] + B[0]) / 2 - 0.15, (A[1] + B[1]) / 2 + 0.05, "15", ha="right", va="bottom", fontsize=13)
ax.text((A[0] + C[0]) / 2 + 0.15, (A[1] + C[1]) / 2 + 0.05, "20", ha="left", va="bottom", fontsize=13)
ax.text(C[0] + 0.9, -0.3, "dönme ekseni", ha="right", va="top", fontsize=11.5, color=SOLUK)
ax.set_xlim(B[0] - 0.9, C[0] + 1.1); ax.set_ylim(-0.8, A[1] + 0.6)
kaydet(fig, __file__)
