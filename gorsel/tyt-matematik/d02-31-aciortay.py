import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 31: |AB| = 8, |BC| = 12, |AC| = 10; [BD] açıortay (D ∈ [AC]); [DE] ∥ [BC] (E ∈ [AB]). |DE| = 4,8.
B = np.array([0.0, 0.0]); C = np.array([12.0, 0.0])
ax_ = (64 - 100 + 144) / 24; A = np.array([ax_, np.sqrt(64 - ax_ ** 2)])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
D = A + 0.4 * (C - A); E = A + 0.4 * (B - A)
print("AB", uz(A, B), "AC", uz(A, C), "AD", uz(A, D), "DE", uz(D, E), "DE yatay", D[1] - E[1])
G = (A + B + C) / 3
def kenar(P, Q, metin, d=0.6, k=0.5, renk=YAZI):
    Mo = P + k * (Q - P); tt = (Q - P) / uz(P, Q); n = np.array([-tt[1], tt[0]])
    if np.dot(n, Mo - G) < 0: n = -n
    ax.text(*(Mo + d * n), metin, ha="center", va="center", fontsize=13, color=renk)
fig, ax = sekil(5.6, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(B, D), color=MAVI, lw=1.8)
ax.plot(*zip(E, D), color=KIRMIZI, lw=2.0)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *D, renk=MAVI); nokta(ax, *E, renk=KIRMIZI)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1] - 0.1, "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1] - 0.1, "C", ha="left", va="center")
ax.text(D[0] + 0.3, D[1] + 0.2, "D", ha="left", va="bottom", color=MAVI)
ax.text(E[0] - 0.3, E[1] + 0.1, "E", ha="right", va="center", color=KIRMIZI)
kenar(A, B, "8", k=0.72); kenar(A, C, "10", k=0.72); kenar(B, C, "12")
ax.text((D[0] + E[0]) / 2, D[1] + 0.3, "?", ha="center", va="bottom", color=KIRMIZI, fontsize=14)
aci(ax, B, C, D, r=1.4, renk=MAVI); aci(ax, B, D, A, r=1.6, renk=MAVI)
ax.set_xlim(-1.2, 13.2); ax.set_ylim(-1.2, A[1] + 1.0)
kaydet(fig, __file__)
