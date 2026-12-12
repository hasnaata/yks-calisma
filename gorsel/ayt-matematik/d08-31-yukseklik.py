import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 31: |BC| = 20, |AH| = 12, |CK| = 16, |AB| = 15 (istenen). sin B = 4/5.
sB, cB = 4 / 5, 3 / 5
B = np.array([0.0, 0.0]); C = np.array([20.0, 0.0]); A = 15 * np.array([cB, sB])
H = np.array([A[0], 0.0])
u = A / 15; K = (C @ u) * u
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AH", uz(A, H), "CK", uz(C, K), "AB", uz(A, B), "AC", uz(A, C), "BK", uz(B, K))
fig, ax = sekil(6, 3.9)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8, ls="--"); ax.plot(*zip(C, K), color=MAVI, lw=1.8, ls="--")
def dik(P, d1, d2, s=0.7):
    d1 = d1 / np.linalg.norm(d1); d2 = d2 / np.linalg.norm(d2)
    ax.plot(*zip(P + s * d1, P + s * (d1 + d2), P + s * d2), color=YAZI, lw=1.1)
dik(H, C - H, A - H); dik(K, B - K, C - K)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *H, renk=KIRMIZI); nokta(ax, *K, renk=MAVI)
ax.text(A[0], A[1] + 0.5, "A", ha="center", va="bottom")
ax.text(B[0] - 0.5, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.5, C[1], "C", ha="left", va="center")
ax.text(H[0], H[1] - 0.6, "H", ha="center", va="top", color=KIRMIZI)
ax.text(K[0] - 0.5, K[1] + 0.4, "K", ha="right", va="center", color=MAVI)
ax.text(A[0] + 0.25, A[1] / 2 - 1.2, "12", color=KIRMIZI, ha="left")
M = (C + K) / 2; ax.text(M[0] - 0.3, M[1] - 1.0, "16", color=MAVI, ha="center", va="center")
ax.annotate("", xy=(C[0], -1.5), xytext=(B[0], -1.5), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(10, -1.75, "20", ha="center", va="top")
M = (A + B) / 2; ax.text(M[0] - 0.7, M[1] + 0.2, "?", ha="right", va="center", color=KIRMIZI, fontsize=15)
ax.set_xlim(-1.5, 21.5); ax.set_ylim(-3, A[1] + 1.5)
kaydet(fig, __file__)
