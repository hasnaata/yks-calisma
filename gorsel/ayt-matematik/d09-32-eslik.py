import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 32: |AB| = 5, |AC| = 7, |BC| = 8 (şekil için); M, [BC]'nin orta noktası; D, AM'nin uzantısında, |MD| = |AM|.
B = np.array([0.0, 0.0]); C = np.array([8.0, 0.0])
ax_ = (25 - 49 + 64) / 16; A = np.array([ax_, np.sqrt(25 - ax_ ** 2)])
M = (B + C) / 2; D = 2 * M - A
print("AB", np.linalg.norm(A - B), "AC", np.linalg.norm(A - C), "AM", np.linalg.norm(A - M), "CD", np.linalg.norm(C - D))
fig, ax = sekil(5, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, M), color=MAVI)
ax.plot(*zip(M, D), color=MAVI, ls="--", lw=1.6)
ax.plot(*zip(C, D), color=SOLUK, ls="--", lw=1.4)
for P in (A, B, C, M, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(M[0] + 0.25, M[1] + 0.25, "M", ha="left", va="bottom")
ax.text(D[0], D[1] - 0.3, "D", ha="center", va="top")
ax.text((A[0] + B[0]) / 2 - 0.35, (A[1] + B[1]) / 2, "5", ha="right", va="center")
ax.text((A[0] + C[0]) / 2 + 0.35, (A[1] + C[1]) / 2, "7", ha="left", va="center")
for P, Q, k in ((B, M, 1), (M, C, 1), (A, M, 2), (M, D, 2)):
    O = (P + Q) / 2; t = (Q - P) / np.linalg.norm(Q - P); n = np.array([-t[1], t[0]])
    for j in range(k):
        s = (j - (k - 1) / 2) * 0.18
        ax.plot(*zip(O + s * t - 0.2 * n, O + s * t + 0.2 * n), color=KIRMIZI if k == 1 else MAVI, lw=1.6)
ax.set_xlim(-1, 9); ax.set_ylim(D[1] - 0.9, A[1] + 0.9)
kaydet(fig, __file__)
