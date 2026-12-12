import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 31: B dik, |AB| = 18, |BC| = 24, |AC| = 30; E, AC'nin orta noktası; G ağırlık merkezi, |GE| = 5.
B = np.array([0.0, 0.0]); A = np.array([0.0, 18.0]); C = np.array([24.0, 0.0])
E = (A + C) / 2; G = (A + B + C) / 3
print("GE", np.linalg.norm(E - G), "BE", np.linalg.norm(E - B))
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(B, E), color=MAVI, lw=2)
ax.plot([0, 1.6, 1.6], [1.6, 1.6, 0], color=YAZI, lw=1.2)  # dik açı
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *E, renk=MAVI); nokta(ax, *G, renk=KIRMIZI)
ax.text(A[0] - 0.8, A[1], "A", ha="right", va="center")
ax.text(B[0] - 0.8, B[1] - 0.5, "B", ha="right", va="center")
ax.text(C[0] + 0.8, C[1] - 0.5, "C", ha="left", va="center")
ax.text(E[0] + 0.7, E[1] + 0.6, "E", ha="left", va="bottom", color=MAVI)
ax.text(G[0] + 0.3, G[1] - 1.4, "G", ha="left", va="center", color=KIRMIZI)
ax.text(-1.2, 9, "18", ha="right", va="center")
M = (G + E) / 2; ax.text(M[0] - 0.9, M[1] + 1.1, "5", ha="center", va="center", color=MAVI)
# AE = EC çentikleri
for P, Q in ((A, E), (E, C)):
    Mo = (P + Q) / 2; d = (Q - P) / np.linalg.norm(Q - P); n = np.array([-d[1], d[0]])
    ax.plot(*zip(Mo - 0.7 * n, Mo + 0.7 * n), color=YAZI, lw=1.4)
ax.set_xlim(-3, 27); ax.set_ylim(-2, 20)
kaydet(fig, __file__)
