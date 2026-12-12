import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 33: ABCD paralelkenar, A = 70; E ∈ [AB], |AD| = |DE| = |DC|. ECB = 15.
s = 5.0
A = np.array([0.0, 0.0]); B = np.array([s, 0.0])
D = s * np.array([np.cos(np.radians(70)), np.sin(np.radians(70))]); C = D + (B - A)
E = np.array([2 * D[0], 0.0])
def acisi(K, P, Q):
    u, v = P - K, Q - K; return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("DE", np.linalg.norm(D - E), "DC", np.linalg.norm(C - D), "ECB", acisi(C, E, B), "DCE", acisi(C, D, E))
fig, ax = sekil(5.6, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(D, E, C), color=MAVI)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0] - 0.25, A[1] - 0.1, "A", ha="right", va="center")
ax.text(B[0] + 0.25, B[1] - 0.1, "B", ha="left", va="center")
ax.text(C[0] + 0.25, C[1] + 0.1, "C", ha="left", va="center")
ax.text(D[0] - 0.25, D[1] + 0.1, "D", ha="right", va="center")
ax.text(E[0], E[1] - 0.3, "E", ha="center", va="top")
aci(ax, A, B, D, r=0.6, ad="70°", renk=YESIL)
aci(ax, C, E, B, r=1.3, ad="?", renk=KIRMIZI)
for P, Q, k in ((A, D, 1), (D, E, 1), (D, C, 1)):
    M = (P + Q) / 2; t = (Q - P) / np.linalg.norm(Q - P); n = np.array([-t[1], t[0]])
    ax.plot(*zip(M - 0.18 * n, M + 0.18 * n), color=YAZI, lw=1.6)
ax.set_xlim(-0.8, C[0] + 0.8); ax.set_ylim(-0.8, D[1] + 0.7)
kaydet(fig, __file__)
