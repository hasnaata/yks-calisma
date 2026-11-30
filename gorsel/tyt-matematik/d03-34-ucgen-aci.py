import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 34: [BD] açıortay, D ∈ [AC], |AB| = |BD| = |DC|. Gerçek açılar: A = B = 72, C = 36.
B = np.array([0.0, 0.0]); C = np.array([10.0, 0.0])
AB = 10 * np.sin(np.radians(36)) / np.sin(np.radians(72))
A = B + AB * np.array([np.cos(np.radians(72)), np.sin(np.radians(72))])
# D: B'den 36° ile çıkan açıortayın AC ile kesişimi
yon = np.array([np.cos(np.radians(36)), np.sin(np.radians(36))])
t = np.linalg.solve(np.column_stack([yon, -(C - A)]), A - B)
D = B + t[0] * yon
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AB", uz(A, B), "BD", uz(B, D), "DC", uz(D, C))
fig, ax = sekil(5.6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(B, D), color=MAVI, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0] - 0.1, A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0] + 0.15, D[1] + 0.3, "D", ha="left", va="bottom")
def cizik(P, Q, n=1):
    M = (P + Q) / 2; u = (Q - P) / uz(P, Q); nn = np.array([-u[1], u[0]]) * 0.22
    for k in range(n):
        o = M + (k - (n - 1) / 2) * 0.16 * u
        ax.plot(*zip(o - nn, o + nn), color=KIRMIZI, lw=1.6)
cizik(A, B); cizik(B, D); cizik(D, C)
aci(ax, B, A, D, r=1.1, renk=MAVI); aci(ax, B, D, C, r=1.3, renk=MAVI)
aci(ax, C, B, A, r=1.6, ad="?", renk=KIRMIZI)
ax.set_xlim(-1, 11); ax.set_ylim(-0.5, A[1] + 0.9)
kaydet(fig, __file__)
