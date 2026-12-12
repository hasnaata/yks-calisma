import sys; sys.path.insert(0, "tools")
from cizim import *

r = np.radians
A = np.array([0.0, 0.0]); B = np.array([10.0, 0.0])
C = 10 * np.cos(r(26)) * np.array([np.cos(r(26)), np.sin(r(26))])
D = 5.0 * np.array([np.cos(r(52)), np.sin(r(52))])
fig, ax = sekil(5.8, 3.6)
ax.axis("off"); ax.set_aspect("equal")
ax.plot([A[0], B[0], C[0], D[0], A[0]], [A[1], B[1], C[1], D[1], A[1]], color=YAZI)
ax.plot([A[0], C[0]], [A[1], C[1]], color=MAVI)
# C'deki dik açı (ACB)
u1 = (A - C) / np.linalg.norm(A - C); u2 = (B - C) / np.linalg.norm(B - C); k = 0.45
ax.plot([C[0] + k*u1[0], C[0] + k*(u1[0]+u2[0]), C[0] + k*u2[0]], [C[1] + k*u1[1], C[1] + k*(u1[1]+u2[1]), C[1] + k*u2[1]], color=SOLUK, lw=1.2)
aci(ax, B, C, A, r=0.8, ad="64°", renk=MAVI)
aci(ax, D, A, C, r=0.6, ad="?", renk=KIRMIZI)
# eşit uzunluk çentikleri AD ve DC
for P, Q in ((A, D), (D, C)):
    M = (P + Q) / 2; v = (Q - P) / np.linalg.norm(Q - P); n = np.array([-v[1], v[0]])
    ax.plot([M[0] - 0.22*n[0], M[0] + 0.22*n[0]], [M[1] - 0.22*n[1], M[1] + 0.22*n[1]], color=KIRMIZI, lw=1.8)
nokta(ax, *A, "A", dx=-0.6, dy=-0.5)
nokta(ax, *B, "B", dx=0.2, dy=-0.5)
nokta(ax, *C, "C", dx=0.2, dy=0.15)
nokta(ax, *D, "D", dx=-0.6, dy=0.15)
ax.set_xlim(-1, 11); ax.set_ylim(-1, 5)
kaydet(fig, __file__)
