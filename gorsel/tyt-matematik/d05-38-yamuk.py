import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 38: ikizkenar yamuk, |AB| = 10, |DC| = 4, köşegenler dik. Gerçek yükseklik 7.
A = np.array([0.0, 0.0]); B = np.array([10.0, 0.0]); D = np.array([3.0, 7.0]); C = np.array([7.0, 7.0])
t = np.linalg.solve(np.column_stack([C - A, -(D - B)]), B - A); K = A + t[0] * (C - A)
print("AC.BD", np.dot(C - A, D - B), "AD", np.linalg.norm(D - A), "BC", np.linalg.norm(C - B))
fig, ax = sekil(4.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=YESIL_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, C), color=MAVI, lw=1.6); ax.plot(*zip(B, D), color=MAVI, lw=1.6)
u = (C - A) / np.linalg.norm(C - A) * 0.5; w = (D - B) / np.linalg.norm(D - B) * 0.5
ax.plot(*zip(K + u, K + u + w, K + w), color=SOLUK, lw=1.3)
for P in (A, B, C, D, K): nokta(ax, *P)
ax.text(-0.35, -0.1, "A", ha="right", va="center"); ax.text(10.35, -0.1, "B", ha="left", va="center")
ax.text(C[0] + 0.3, C[1] + 0.2, "C", ha="left", va="bottom"); ax.text(D[0] - 0.3, D[1] + 0.2, "D", ha="right", va="bottom")
ax.text(K[0], K[1] - 0.45, "E", ha="center", va="top")
ax.text(5, -0.4, "10", ha="center", va="top"); ax.text(5, 7.3, "4", ha="center", va="bottom")
ax.set_xlim(-1.3, 11.3); ax.set_ylim(-1.4, 8.3)
kaydet(fig, __file__)
