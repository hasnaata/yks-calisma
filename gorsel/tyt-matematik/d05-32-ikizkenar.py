import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 32: |AB| = |AC|, D ∈ [AC], |BD| = |BC|, m(ABD) = 30°. Gerçek açılar: A = 40, B = C = 70, DBC = 40.
B = np.array([0.0, 0.0]); C = np.array([5.0, 0.0])
h = 2.5 / np.tan(np.radians(20)); A = np.array([2.5, h])
yon = np.array([np.cos(np.radians(40)), np.sin(np.radians(40))])
t = np.linalg.solve(np.column_stack([yon, -(C - A)]), A - B); D = B + t[0] * yon
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AB", uz(A, B), "AC", uz(A, C), "BD", uz(B, D), "BC", uz(B, C))
fig, ax = sekil(3.6, 5.2)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(B, D), color=MAVI, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.05, B[1] - 0.25, "B", ha="right", va="top")
ax.text(C[0] + 0.05, C[1] - 0.25, "C", ha="left", va="top")
ax.text(D[0] - 0.3, D[1] + 0.2, "D", ha="right", va="bottom")
def cizik(P, Q, n=1):
    M = (P + Q) / 2; u = (Q - P) / uz(P, Q); nn = np.array([-u[1], u[0]]) * 0.2
    for k in range(n):
        o = M + (k - (n - 1) / 2) * 0.17 * u
        ax.plot(*zip(o - nn, o + nn), color=KIRMIZI, lw=1.6)
def olcu(P, Q, d):
    """PQ'ya paralel, d kadar dışarıda ölçü çizgisi; uçları çizgili, ortasında tek çentik (D noktasıyla karışmasın)."""
    u = (Q - P) / uz(P, Q); nn = np.array([-u[1], u[0]]) * d
    ax.plot(*zip(P + nn, Q + nn), color=SOLUK, lw=1.2)
    for X in (P, Q): ax.plot(*zip(X + nn * 0.75, X + nn * 1.25), color=SOLUK, lw=1.2)
    cizik(P + nn, Q + nn)
olcu(A, B, -0.75); olcu(C, A, -0.75); cizik(B, D, 2); cizik(B, C, 2)
aci(ax, B, A, D, r=1.3, ad="30°", renk=MAVI)
aci(ax, A, B, C, r=1.1, ad="x", renk=KIRMIZI)
ax.set_xlim(-1.5, 6.5); ax.set_ylim(-1.0, h + 0.9)
kaydet(fig, __file__)
