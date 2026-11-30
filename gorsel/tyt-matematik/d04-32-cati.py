import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 32: çatı makası. A'da dik açı, AH ⊥ BC, |AH| = 2,4 m, tan(C) = 4/3.
# Buradan |HC| = 1,8 m, |BH| = 3,2 m, |BC| = 5 m (çizim bu ölçülerle).
H = np.array([0.0, 0.0]); B = np.array([-3.2, 0.0]); C = np.array([1.8, 0.0]); A = np.array([0.0, 2.4])
print("A açısı", np.degrees(np.arccos(np.dot(B - A, C - A) / np.linalg.norm(B - A) / np.linalg.norm(C - A))))
def dik(K, P, Q, r=0.3):
    u = (P - K) / np.linalg.norm(P - K) * r; w = (Q - K) / np.linalg.norm(Q - K) * r
    ax.plot(*zip(K + u, K + u + w, K + w), color=YAZI, lw=1.2)
fig, ax = sekil(5.6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(B, A, C), color=SARI, lw=4, solid_capstyle="round")
ax.plot(*zip(B, C), color=SARI, lw=4, solid_capstyle="round")
ax.plot(*zip(A, H), color=MAVI, lw=3)
dik(A, B, C); dik(H, C, A)
for P in (A, B, C, H): nokta(ax, *P)
ax.text(A[0], A[1] + 0.22, "A", ha="center", va="bottom")
ax.text(B[0] - 0.22, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.22, C[1], "C", ha="left", va="center")
ax.text(H[0], H[1] - 0.22, "H", ha="center", va="top")
ax.text(-0.15, 1.1, "2,4 m", ha="right", va="center", color=MAVI)
aci(ax, C, B, A, r=0.45)
ax.text(C[0] - 0.85, 0.2, "α", ha="center", va="center", color=MAVI, fontsize=14)
ax.annotate("", xy=(B[0], -0.75), xytext=(C[0], -0.75), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
ax.text((B[0] + C[0]) / 2, -0.85, "?", ha="center", va="top", color=KIRMIZI, fontsize=15)
ax.set_xlim(-3.8, 2.4); ax.set_ylim(-1.35, 2.95)
kaydet(fig, __file__)
