import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 33: AD:DB = 1:2, BE:EC = 3:1, CF = FA; A(ABC) = 48, sorulan A(DEF) = 10.
B = np.array([0.0, 0.0]); C = np.array([12.0, 0.0]); A = np.array([4.0, 8.0])
D = A + (B - A) / 3; E = B + (C - B) * 3 / 4; F = (C + A) / 2
alan = lambda P, Q, R: abs((Q[0]-P[0])*(R[1]-P[1]) - (R[0]-P[0])*(Q[1]-P[1])) / 2
print("oran", alan(D, E, F) / alan(A, B, C))
G = (A + B + C) / 3
fig, ax = sekil(5.6, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([D, E, F], closed=True, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8))
ax.plot(*zip(A, B, C, A), color=YAZI)
for P in (A, B, C): nokta(ax, *P)
for P in (D, E, F): nokta(ax, *P, renk=SARI)
ax.text(A[0], A[1] + 0.45, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1] - 0.2, "B", ha="right", va="center")
ax.text(C[0] + 0.4, C[1] - 0.2, "C", ha="left", va="center")
ax.text(D[0] - 0.45, D[1] + 0.1, "D", ha="right", va="center", color=SARI)
ax.text(E[0], E[1] - 0.5, "E", ha="center", va="top", color=SARI)
ax.text(F[0] + 0.4, F[1] + 0.2, "F", ha="left", va="center", color=SARI)
def yaz(P, Q, metin, d=0.6):
    Mo = (P + Q) / 2; tt = (Q - P) / np.linalg.norm(Q - P); n = np.array([-tt[1], tt[0]])
    if np.dot(n, Mo - G) < 0: n = -n
    ax.text(*(Mo + d * n), metin, ha="center", va="center", fontsize=13)
yaz(A, D, "k"); yaz(D, B, "2k"); yaz(B, E, "3m"); yaz(E, C, "m"); yaz(C, F, "n"); yaz(F, A, "n")
ax.set_xlim(-1.2, 13.2); ax.set_ylim(-1.2, 9.2)
kaydet(fig, __file__)
