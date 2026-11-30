import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 38: ABCD paralelkenarı; A ve B açıortayları [DC] üzerindeki K noktasında kesişir. |AK| = 6, |BK| = 8.
A = np.array([0.0, 0.0]); B = np.array([10.0, 0.0]); D = np.array([-1.4, 4.8]); C = D + (B - A); K = D + np.array([5.0, 0.0])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
def acik(Kk, X, Y): return np.degrees(np.arccos(np.dot(X - Kk, Y - Kk) / uz(X, Kk) / uz(Y, Kk)))
print("AD", uz(A, D), "AK", uz(A, K), "BK", uz(B, K), "DAK", acik(A, D, K), "KAB", acik(A, K, B), "ABK", acik(B, A, K), "KBC", acik(B, K, C), "AKB", acik(K, A, B))
fig, ax = sekil(6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, K, B), color=KIRMIZI, lw=1.8)
for P in (A, B, C, D, K): nokta(ax, *P)
ax.text(A[0] - 0.3, A[1] - 0.3, "A", ha="center", va="center")
ax.text(B[0] + 0.3, B[1] - 0.3, "B", ha="center", va="center")
ax.text(C[0] + 0.3, C[1] + 0.3, "C", ha="center", va="center")
ax.text(D[0] - 0.3, D[1] + 0.3, "D", ha="center", va="center")
ax.text(K[0], K[1] + 0.35, "K", ha="center", va="bottom")
aci(ax, A, D, K, r=0.9, renk=MAVI); aci(ax, A, K, B, r=1.1, renk=MAVI)
aci(ax, B, A, K, r=0.9, renk=YESIL); aci(ax, B, K, C, r=1.1, renk=YESIL)
def kenar(P, Q, s, d=0.4, ic=(4.3, 2.4)):
    M = (P + Q) / 2; u = (Q - P) / uz(P, Q); n = np.array([-u[1], u[0]])
    if np.dot(n, np.array(ic) - M) > 0: n = -n
    ax.text(*(M - d * n * -1 if False else M + d * n), s, ha="center", va="center", color=KIRMIZI)
kenar(A, K, "6", ic=(-1, 4)); kenar(K, B, "8", ic=(9, 4.5))
ax.set_xlim(-2.2, 9.8 + 1.2); ax.set_ylim(-0.9, 5.6)
kaydet(fig, __file__)
