import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 31: AH = 8, BH = 6, HC = 12; AD kenarortay, G ağırlık merkezi; |GH| = 10/3.
A, B, C, H = np.array([0, 8.]), np.array([-6, 0.]), np.array([12, 0.]), np.array([0, 0.])
D = (B + C) / 2; G = (A + B + C) / 3
fig, ax = sekil(6, 3.4)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot([A[0], H[0]], [A[1], H[1]], color=KIRMIZI, lw=2, ls=(0, (5, 3)), zorder=3)
ax.plot([A[0], D[0]], [A[1], D[1]], color=MAVI, lw=2.2, zorder=3)
ax.plot([G[0], H[0]], [G[1], H[1]], color=YESIL, lw=2, ls=(0, (2, 2)), zorder=3)
r = 0.6; ax.plot([r, r, 0], [0, r, r], color=YAZI, lw=1.3, zorder=4)
for P, s, dx, dy in [(A, "A", 0, 0.45), (B, "B", -0.55, -0.1), (C, "C", 0.55, -0.1), (H, "H", -0.1, -0.75), (D, "D", 0.1, -0.75)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
nokta(ax, *G, "G", dx=0.3, dy=0.15)
# BD = DC çentikleri
for M in [(B + D) / 2, (D + C) / 2]:
    ax.plot([M[0] - 0.15, M[0] + 0.15], [-0.35, 0.35], color=YAZI, lw=1.4, zorder=4)
ax.text(-3, -0.85, "6", ha="center", fontsize=13)
ax.annotate("", xy=(0, -1.6), xytext=(12, -1.6), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.1))
ax.text(6, -2.2, "12", ha="center", va="center", fontsize=13)
ax.text(-0.55, 4.8, "8", ha="center", va="center", fontsize=13, color=KIRMIZI)
ax.text(0.45, 1.75, "?", ha="center", va="center", fontsize=14, color=YESIL, fontweight="bold")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-7, 13); ax.set_ylim(-2.7, 9)
kaydet(fig, __file__)
