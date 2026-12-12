import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 32: |AB| = |AC| = 10, |BC| = 16, D ∈ [BC], |BD| = 2.
# Yükseklik AH = 6 (H orta nokta, BH = 8), HD = 6, |AD| = √(36 + 36) = 6√2.
B = np.array([0.0, 0.0]); C = np.array([16.0, 0.0]); A = np.array([8.0, 6.0])
D = np.array([2.0, 0.0]); H = np.array([8.0, 0.0])
print("AB", np.linalg.norm(A - B), "AC", np.linalg.norm(A - C), "AD", np.linalg.norm(A - D))
fig, ax = sekil(6.0, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=KIRMIZI, lw=2.0)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *D, renk=KIRMIZI)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.35, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.35, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.4, "D", ha="center", va="top", color=KIRMIZI)
ax.text(3.6, 3.9, "10", ha="center", va="center")
ax.text(12.4, 3.9, "10", ha="center", va="center")
m = (A + D) / 2; ax.text(m[0] + 0.45, m[1] - 0.25, "?", ha="left", va="center", color=KIRMIZI)
# eş kenar çentikleri
for X, Y in ((A, B), (A, C)):
    M = (X + Y) / 2; d = (Y - X) / np.linalg.norm(Y - X); n = np.array([-d[1], d[0]]) * 0.3
    ax.plot(*zip(M - n, M + n), color=YAZI, lw=1.4)
ax.text(1.0, -0.4, "2", ha="center", va="top")
ax.annotate("", xy=(16, -1.5), xytext=(0, -1.5), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(8, -1.8, "16", ha="center", va="top")
ax.set_xlim(-1.4, 17.4); ax.set_ylim(-3.0, 7.2)
kaydet(fig, __file__)
