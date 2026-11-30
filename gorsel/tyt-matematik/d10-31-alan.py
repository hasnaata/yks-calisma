import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 31: |BD| = 6, |DC| = 10, E, [AD]'nin orta noktası; A(ABC) = 96 => yükseklik 12, A(EDC) = 30.
B = np.array([0.0, 0.0]); D = np.array([6.0, 0.0]); C = np.array([16.0, 0.0]); A = np.array([4.5, 12.0]); E = (A + D) / 2
print("alan ABC", 16 * A[1] / 2, "EDC", 0.5 * abs((D-E)[0]*(C-E)[1]-(D-E)[1]*(C-E)[0]))
fig, ax = sekil(5, 4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([E, D, C], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI, lw=1.8)
ax.plot(*zip(E, C), color=SARI, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
nokta(ax, *E, renk=MAVI)
def cizik(P, Q, n=1):
    M = (P + Q) / 2; u = (Q - P) / np.linalg.norm(Q - P); v = np.array([-u[1], u[0]])
    for k in range(n):
        c = M + u * (k - (n - 1) / 2) * 0.35
        ax.plot(*zip(c - v * 0.35, c + v * 0.35), color=MAVI, lw=1.6)
cizik(A, E); cizik(E, D)
ax.text(A[0], A[1] + 0.5, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.5, "D", ha="center", va="top")
ax.text(E[0] - 0.5, E[1], "E", ha="right", va="center", color=MAVI)
ax.text(3.0, -0.5, "6", ha="center", va="top")
ax.text(11.0, -0.5, "10", ha="center", va="top")
ax.set_xlim(-1.5, 17.5); ax.set_ylim(-1.8, 13.6)
kaydet(fig, __file__)
