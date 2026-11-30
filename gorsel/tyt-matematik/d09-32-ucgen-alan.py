import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 32: |BD| = 4, |DC| = 6, A(ABC) = 60 (yükseklik 12), E, [AD]'nin orta noktası. A(EDC) = 18.
B = np.array([0.0, 0.0]); D = np.array([4.0, 0.0]); C = np.array([10.0, 0.0]); A = np.array([2.5, 12.0])
E = (A + D) / 2
print("alan", 10 * 12 / 2)
def cizik(ax, P, Q, n=1, L=0.35):
    M = (P + Q) / 2; u = (Q - P) / np.linalg.norm(Q - P); v = np.array([-u[1], u[0]])
    for i in range(n):
        c = M + (i - (n - 1) / 2) * 0.25 * u
        ax.plot(*zip(c - L * v, c + L * v), color=YAZI, lw=1.4)
fig, ax = sekil(4.2, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([E, D, C], closed=True, facecolor=KIRMIZI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=YAZI); ax.plot(*zip(E, C), color=KIRMIZI)
for P in (A, B, C, D, E): nokta(ax, *P)
cizik(ax, A, E); cizik(ax, E, D)
ax.text(A[0], A[1] + 0.4, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.5, "D", ha="center", va="top")
ax.text(E[0] + 0.45, E[1] + 0.1, "E", ha="left", va="center")
ax.text(2.0, -0.5, "4", ha="center", va="top"); ax.text(7.0, -0.5, "6", ha="center", va="top")
ax.text(5.6, 1.4, "?", ha="center", va="center", color=KIRMIZI, fontsize=15)
ax.set_xlim(-1.3, 11.3); ax.set_ylim(-1.7, 13.4)
kaydet(fig, __file__)
