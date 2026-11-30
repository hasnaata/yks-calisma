import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 38: deltoid, AB = AD = 10, CB = CD, BD = 12, BCD = 90. AK = 8, KC = 6, AC = 14, alan 84.
B = np.array([-6.0, 0.0]); D = np.array([6.0, 0.0]); A = np.array([0.0, 8.0]); C = np.array([0.0, -6.0])
print("AB", np.linalg.norm(A - B), "CB", np.linalg.norm(C - B), "BCD", np.degrees(np.arccos(np.dot(B - C, D - C) / 72)))
fig, ax = sekil(4.4, 5.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(B, D), color=SOLUK, lw=1.4, ls="--")
u = (B - C) / np.linalg.norm(B - C); v = (D - C) / np.linalg.norm(D - C); r = 0.8
ax.plot(*zip(C + r * u, C + r * (u + v), C + r * v), color=KIRMIZI, lw=1.2)
for P, Q in ((B, C), (D, C)):
    m = (P + Q) / 2; t = (Q - P) / np.linalg.norm(Q - P); nn = np.array([-t[1], t[0]])
    for o in (-0.12, 0.12): ax.plot(*zip(m + o * t - 0.3 * nn, m + o * t + 0.3 * nn), color=YAZI, lw=1.4)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom"); ax.text(B[0] - 0.35, B[1], "B", ha="right", va="center")
ax.text(C[0], C[1] - 0.35, "C", ha="center", va="top"); ax.text(D[0] + 0.35, D[1], "D", ha="left", va="center")
ax.text(-3.6, 4.5, "10", ha="right", va="center"); ax.text(3.6, 4.5, "10", ha="left", va="center")
ax.text(0, 0.35, "12", ha="center", va="bottom", color=SOLUK)
ax.set_xlim(-7.8, 7.8); ax.set_ylim(-7.4, 9.4)
kaydet(fig, __file__)
