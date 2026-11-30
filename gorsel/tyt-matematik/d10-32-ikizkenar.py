import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 32: |AB| = |AC|, |AD| = |DC|, m(ADB) = 70 => m(C) = 35, m(BAD) = 75.
c = np.radians(35)
B = np.array([0.0, 0.0]); C = np.array([10.0, 0.0]); A = np.array([5.0, 5 * np.tan(c)])
x = (100 - 25 - A[1] ** 2) / 10   # |DC| = |DA|
D = np.array([x, 0.0])
ang = lambda k, p, q: np.degrees(np.arccos(np.dot(p - k, q - k) / np.linalg.norm(p - k) / np.linalg.norm(q - k)))
print("AD", np.linalg.norm(A - D), "DC", 10 - x, "ADB", ang(D, A, B), "BAD", ang(A, B, D))
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=YAZI)
for P in (A, B, C, D): nokta(ax, *P)
def cizik(P, Q, n=1, renk=MAVI):
    M = (P + Q) / 2; u = (Q - P) / np.linalg.norm(Q - P); v = np.array([-u[1], u[0]])
    for k in range(n):
        c0 = M + u * (k - (n - 1) / 2) * 0.22
        ax.plot(*zip(c0 - v * 0.22, c0 + v * 0.22), color=renk, lw=1.6)
cizik(A, B); cizik(A, C)
cizik(A, D, 2, KIRMIZI); cizik(D, C, 2, KIRMIZI)
aci(ax, D, B, A, r=0.7, ad="", renk=MAVI)
ax.text(D[0] - 1.15, 0.38, "70°", ha="center", va="center", color=MAVI, fontsize=12)
aci(ax, A, B, D, r=0.9, ad="", renk=KIRMIZI)
ax.text(A[0] - 0.05, A[1] - 1.35, "x", ha="center", va="center", color=KIRMIZI, fontsize=14)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.35, "D", ha="center", va="top")
ax.set_xlim(-1, 11); ax.set_ylim(-1.0, 4.6)
kaydet(fig, __file__)
