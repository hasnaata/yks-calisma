import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 33: |AB| = 4, |AD| = 6, |BC| = 8, |CD| = 7; BD bilinmiyor (çizimde 9, izin verilen bir değer).
B = np.array([0.0, 0.0]); D = np.array([9.0, 0.0])
xa = (16 - 36 + 81) / 18; A = np.array([xa, np.sqrt(16 - xa ** 2)])
xc = (64 - 49 + 81) / 18; C = np.array([xc, -np.sqrt(64 - xc ** 2)])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AB", uz(A, B), "AD", uz(A, D), "BC", uz(B, C), "CD", uz(C, D))
cosA = (16 + 36 - 81) / 48; cosC = (64 + 49 - 81) / 112; print("cosA", cosA, "cosC", cosC)
def kenar(P, Q, metin, merkez, d=0.5, k=0.5, renk=YAZI):
    Mo = P + k * (Q - P); tt = (Q - P) / uz(P, Q); n = np.array([-tt[1], tt[0]])
    if np.dot(n, Mo - merkez) < 0: n = -n
    ax.text(*(Mo + d * n), metin, ha="center", va="center", fontsize=13, color=renk)
fig, ax = sekil(5.2, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=YESIL_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(B, D), color=KIRMIZI, lw=1.8, ls="--")
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0], C[1] - 0.3, "C", ha="center", va="top")
ax.text(D[0] + 0.3, D[1], "D", ha="left", va="center")
Q = (A + B + C + D) / 4
kenar(A, B, "4", Q); kenar(A, D, "6", Q); kenar(B, C, "8", Q); kenar(C, D, "7", Q)
ax.text(5.6, 0.25, "?", ha="center", va="bottom", color=KIRMIZI, fontsize=14)
ax.set_xlim(-1.0, 10.0); ax.set_ylim(C[1] - 0.9, A[1] + 0.9)
kaydet(fig, __file__)
