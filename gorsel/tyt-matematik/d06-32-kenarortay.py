import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 32: AH = 12, AD = 13 (HD = 5), BH = 4, D orta nokta, G ağırlık merkezi. A(AGC) = 36.
B = np.array([0.0, 0.0]); H = np.array([4.0, 0.0]); D = np.array([9.0, 0.0]); C = np.array([18.0, 0.0])
A = np.array([4.0, 12.0]); G = A + 2 / 3 * (D - A)
print("AD", np.linalg.norm(A - D), "G", G, "A(AGC)", abs((G - A)[0] * (C - A)[1] - (G - A)[1] * (C - A)[0]) / 2)
fig, ax = sekil(6.0, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, G, C], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8, ls="--")
ax.plot(*zip(A, D), color=MAVI)
ax.plot(*zip(G, C), color=SARI, lw=1.6)
r = 0.7; ax.plot([H[0] - r, H[0] - r, H[0]], [0, r, r], color=KIRMIZI, lw=1.2)
# BD = DC: BC'nin altında uçları çizgili ölçü çizgileri, ortalarında birer çentik (H ile karışmasın)
yo = -1.75
for X, Y in ((B, D), (D, C)):
    ax.plot([X[0], Y[0]], [yo, yo], color=SOLUK, lw=1.2)
    for Z in (X, Y): ax.plot([Z[0], Z[0]], [yo - 0.3, yo + 0.3], color=SOLUK, lw=1.2)
    M = (X[0] + Y[0]) / 2
    ax.plot([M - 0.15, M + 0.15], [yo - 0.35, yo + 0.35], color=YAZI, lw=1.4)
for P in (A, B, C, D, H, G): nokta(ax, *P)
ax.text(A[0], A[1] + 0.4, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(H[0], -0.5, "H", ha="center", va="top"); ax.text(D[0], -0.5, "D", ha="center", va="top")
ax.text(G[0] + 0.45, G[1] + 0.2, "G", ha="left", va="bottom")
ax.text(1.9, 0.3, "4", ha="center", va="bottom")
ax.text(H[0] - 0.4, 6.0, "12", ha="right", va="center", color=KIRMIZI)
ax.text(5.6, 8.4, "13", ha="left", va="center", color=MAVI)
ax.set_xlim(-1.5, 19.5); ax.set_ylim(-2.4, 13.5)
kaydet(fig, __file__)
