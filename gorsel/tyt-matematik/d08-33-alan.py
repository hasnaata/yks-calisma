import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 33: |BD| : |DC| = 2 : 3, E, [AD]'nin orta noktası. A(ABC) = 60, A(BEC) = 30.
B = np.array([0, 0.]); C = np.array([10, 0.]); A = np.array([3, 6.]); D = np.array([4, 0.]); E = (A + D) / 2
print("alan", 0.5 * 10 * 6, "BEC", 0.5 * 10 * E[1])
fig, ax = sekil(6, 3.8)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor="none", edgecolor=YAZI, lw=2.2, zorder=2))
ax.add_patch(patches.Polygon([B, E, C], closed=True, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=1))
ax.plot(*zip(A, D), color=MAVI, lw=2.0, zorder=3)
nokta(ax, *E, ""); nokta(ax, *D, "")
for P, s, dx, dy in [(A, "A", 0, 0.42), (B, "B", -0.4, -0.15), (C, "C", 0.4, -0.15), (D, "D", 0, -0.45), (E, "E", 0.42, 0.12)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
ax.text(2, -0.45, "2k", ha="center", va="center"); ax.text(7, -0.45, "3k", ha="center", va="center")
# AE = ED çentikleri
for M in ((A + E) / 2, (E + D) / 2):
    d = (D - A) / np.linalg.norm(D - A); n = np.array([-d[1], d[0]])
    ax.plot(*zip(M - 0.18 * n, M + 0.18 * n), color=MAVI, lw=1.8)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.8, 10.8); ax.set_ylim(-0.9, 6.8)
kaydet(fig, __file__)
