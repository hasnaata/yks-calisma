import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 32: |AB| = 8, |AC| = 12, |BC| = 10; [AD] ve [BE] açıortay, kesişim I. |AI|/|ID| = 2.
B = np.array([0.0, 0.0]); C = np.array([10.0, 0.0]); A = np.array([1.0, np.sqrt(63)])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
D = B + (C - B) * (4 / 10)   # |BD| = 10·8/20 = 4
E = A + (C - A) * (8 / 18)
# I: AD ile BE kesişimi
M = np.array([D - A, -(E - B)]).T; t, s = np.linalg.solve(M, B - A); I = A + t * (D - A)
print("AB", uz(A, B), "AC", uz(A, C), "BD", uz(B, D), "AE", uz(A, E), "AI/ID", uz(A, I) / uz(I, D))
G = (A + B + C) / 3
def kenar(P, Q, metin, d=0.55, k=0.5):
    Mo = P + k * (Q - P); tt = (Q - P) / uz(P, Q); n = np.array([-tt[1], tt[0]])
    if np.dot(n, Mo - G) < 0: n = -n
    ax.text(*(Mo + d * n), metin, ha="center", va="center", fontsize=13)
fig, ax = sekil(5.5, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI, lw=1.8); ax.plot(*zip(B, E), color=YESIL, lw=1.8)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *D, renk=MAVI); nokta(ax, *E, renk=YESIL); nokta(ax, *I, renk=KIRMIZI)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1] - 0.1, "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1] - 0.1, "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.35, "D", ha="center", va="top", color=MAVI)
ax.text(E[0] + 0.3, E[1] + 0.2, "E", ha="left", va="bottom", color=YESIL)
ax.text(I[0] + 0.3, I[1] + 0.05, "I", ha="left", va="center", color=KIRMIZI)
kenar(A, B, "8"); kenar(A, C, "12", k=0.78); kenar(B, C, "10")
# eşit açı işaretleri
aci(ax, A, B, D, r=1.2, renk=MAVI); aci(ax, A, D, C, r=1.35, renk=MAVI)
aci(ax, B, C, E, r=1.0, renk=YESIL); aci(ax, B, E, A, r=1.15, renk=YESIL)
ax.set_xlim(-1.2, 11.2); ax.set_ylim(-1.2, A[1] + 1.0)
kaydet(fig, __file__)
