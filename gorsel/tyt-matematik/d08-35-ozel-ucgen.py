import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 35: AH ⊥ BC, B = 45, C = 30, |AC| = 12. AH = 6, BH = 6, HC = 6√3; |BC| = 6 + 6√3.
H = np.array([0, 0.]); A = np.array([0, 6.]); B = np.array([-6, 0.]); C = np.array([6 * np.sqrt(3), 0.])
print("AC", np.linalg.norm(A - C), "BC", C[0] - B[0])
fig, ax = sekil(6, 3.4)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8, ls=(0, (5, 3)), zorder=3)
ax.plot([0.55, 0.55, 0], [0, 0.55, 0.55], color=KIRMIZI, lw=1.4)
for P, s, dx, dy in [(A, "A", 0, 0.45), (B, "B", -0.45, -0.15), (C, "C", 0.45, -0.15), (H, "H", 0, -0.5)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
aci(ax, B, C, A, r=1.3, ad="45°", renk=YAZI)
aci(ax, C, A, B, r=1.8, ad="30°", renk=YAZI)
M = (A + C) / 2; ax.text(M[0] + 0.45, M[1] + 0.55, "12", ha="center", va="center")
ax.annotate("", xy=(C[0], -1.25), xytext=(B[0], -1.25), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.3))
ax.text((B[0] + C[0]) / 2, -1.6, "?", ha="center", va="center", color=KIRMIZI, fontsize=14)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-7, C[0] + 1); ax.set_ylim(-2.0, 6.8)
kaydet(fig, __file__)
