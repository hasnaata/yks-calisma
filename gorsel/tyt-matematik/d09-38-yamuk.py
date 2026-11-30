import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 38: ikizkenar yamuk, [AB] ∥ [DC], |AB| = 20, |DC| = 8, çevre 48  =>  bacaklar 10, yükseklik 8, alan 112.
A = np.array([0.0, 0.0]); B = np.array([20.0, 0.0]); C = np.array([14.0, 8.0]); D = np.array([6.0, 8.0])
print("AD", np.linalg.norm(D - A), "BC", np.linalg.norm(C - B), "cevre", 20 + 8 + 20)
def cizik(ax, P, Q, L=0.45):
    M = (P + Q) / 2; u = (Q - P) / np.linalg.norm(Q - P); v = np.array([-u[1], u[0]])
    ax.plot(*zip(M - L * v, M + L * v), color=YAZI, lw=1.4)
fig, ax = sekil(5.4, 2.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2))
for P in (A, B, C, D): nokta(ax, *P)
cizik(ax, A, D); cizik(ax, B, C)
ax.text(A[0] - 0.5, A[1] - 0.3, "A", ha="right", va="top"); ax.text(B[0] + 0.5, B[1] - 0.3, "B", ha="left", va="top")
ax.text(C[0] + 0.5, C[1] + 0.3, "C", ha="left", va="bottom"); ax.text(D[0] - 0.5, D[1] + 0.3, "D", ha="right", va="bottom")
ax.text(10.0, -0.6, "20", ha="center", va="top"); ax.text(10.0, 8.6, "8", ha="center", va="bottom")
ax.set_xlim(-2.0, 22.0); ax.set_ylim(-2.2, 10.2)
kaydet(fig, __file__)
