import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 34: |AB| = 4, |BC| = 9, |AD| = 6, |DC| = 8, |AC| = x (çizimde 11; D açısı geniş).
x = 11.0
A = np.array([0.0, 0.0]); C = np.array([x, 0.0])
bx = (16 - 81 + x * x) / (2 * x); B = np.array([bx, -np.sqrt(16 - bx * bx)])
dx = (36 - 64 + x * x) / (2 * x); D = np.array([dx, np.sqrt(36 - dx * dx)])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
cosD = np.dot(A - D, C - D) / uz(A, D) / uz(C, D)
print("AB", uz(A, B), "BC", uz(B, C), "AD", uz(A, D), "DC", uz(D, C), "D açısı", np.degrees(np.arccos(cosD)))
def kenar(P, Q, metin, G, d=0.5, renk=YAZI):
    Mo = (P + Q) / 2; tt = (Q - P) / uz(P, Q); n = np.array([-tt[1], tt[0]])
    if np.dot(n, Mo - G) < 0: n = -n
    ax.text(*(Mo + d * n), metin, ha="center", va="center", fontsize=13, color=renk)
fig, ax = sekil(5.8, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, C), color=KIRMIZI, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0] - 0.3, 0, "A", ha="right", va="center")
ax.text(C[0] + 0.3, 0, "C", ha="left", va="center")
ax.text(B[0], B[1] - 0.35, "B", ha="center", va="top")
ax.text(D[0], D[1] + 0.35, "D", ha="center", va="bottom")
G1 = (A + C + D) / 3; G2 = (A + B + C) / 3
kenar(A, D, "6", G1); kenar(D, C, "8", G1); kenar(A, B, "4", G2); kenar(B, C, "9", G2)
ax.text(x * 0.62, 0.3, "x", ha="center", va="bottom", fontsize=14, color=KIRMIZI)
ax.set_xlim(-1.0, x + 1.0); ax.set_ylim(B[1] - 1.0, D[1] + 1.0)
kaydet(fig, __file__)
