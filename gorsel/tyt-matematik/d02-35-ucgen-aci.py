import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 35: m(B) = 64°, m(BAD) = 38°, |AD| = |DC|, D ∈ [BC]. m(ACB) = x = 39°.
r = np.radians
B = np.array([0.0, 0.0]); a = 10.0; C = np.array([a, 0.0])
Aa = 180 - 64 - 39
AB = a * np.sin(r(39)) / np.sin(r(Aa)); A = AB * np.array([np.cos(r(64)), np.sin(r(64))])
# D: BD = AB·sin38 / sin78
D = np.array([AB * np.sin(r(38)) / np.sin(r(78)), 0.0])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AD", uz(A, D), "DC", uz(D, C))
def cent(P, Q, n=1):
    M = (P + Q) / 2; t = (Q - P) / uz(P, Q); nn = np.array([-t[1], t[0]]) * 0.28
    for k in range(n):
        o = t * 0.14 * (k - (n - 1) / 2)
        ax.plot(*zip(M + o - nn, M + o + nn), color=YAZI, lw=1.6)
fig, ax = sekil(5.6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI, lw=1.8)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *D, renk=MAVI)
cent(A, D); cent(D, C)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.35, "D", ha="center", va="top", color=MAVI)
aci(ax, B, C, A, r=1.0, ad="64°", renk=MAVI)
aci(ax, A, B, D, r=1.2, ad="38°", renk=MAVI)
aci(ax, C, A, B, r=1.5, ad="x", renk=KIRMIZI)
ax.set_xlim(-1.0, 11.0); ax.set_ylim(-1.0, A[1] + 0.9)
kaydet(fig, __file__)
