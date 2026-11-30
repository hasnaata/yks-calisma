import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 34: AB = 6, BD = 3 (B, AD üzerinde); AE = 4, EC = 6; A(ABC) = 40; A(ADE) = 24.
A = np.array([0, 0.]); u = np.array([1, 0.]); w = np.array([np.cos(np.radians(42)), np.sin(np.radians(42))])
B, D, E, C = A + 6 * u, A + 9 * u, A + 4 * w, A + 10 * w
fig, ax = sekil(5.6, 4.2)
ax.add_patch(patches.Polygon([A, D, E], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=1))
ax.plot([A[0], C[0], B[0], A[0]], [A[1], C[1], B[1], A[1]], color=YAZI, lw=2.2, zorder=3)
ax.plot([B[0], D[0]], [0, 0], color=YAZI, lw=2.2, zorder=3)
ax.plot([D[0], E[0]], [D[1], E[1]], color=KIRMIZI, lw=2.2, zorder=3)
for P in (B, D, E): nokta(ax, *P)
for P, s, dx, dy in [(A, "A", -0.45, -0.15), (B, "B", 0, -0.5), (D, "D", 0.4, -0.2), (E, "E", -0.15, 0.45), (C, "C", 0, 0.45)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
ax.text(3, -0.5, "6", ha="center", va="center", fontsize=13)
ax.text(7.5, -0.5, "3", ha="center", va="center", fontsize=13)
n = np.array([-w[1], w[0]])
for t, s in [(2, "4"), (7, "6")]:
    q = A + t * w + 0.42 * n; ax.text(q[0], q[1], s, ha="center", va="center", fontsize=13)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.9, 9.8); ax.set_ylim(-0.9, C[1] + 0.8)
kaydet(fig, __file__)
