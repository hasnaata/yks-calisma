import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 31: A'da dik ABC, [AH] ⊥ [BC], |AH| = 6, |BH| = x = 4, |HC| = x + 5 = 9.
B = np.array([0.0, 0.0]); H = np.array([4.0, 0.0]); C = np.array([13.0, 0.0]); A = np.array([4.0, 6.0])
print("BAC dik mi:", np.dot(B - A, C - A))
fig, ax = sekil(5.8, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8)
r = 0.5
ax.plot(*zip(H + (r, 0), H + (r, r), H + (0, r)), color=SOLUK, lw=1.3)
u = (B - A) / np.linalg.norm(B - A) * 0.6; w = (C - A) / np.linalg.norm(C - A) * 0.6
ax.plot(*zip(A + u, A + u + w, A + w), color=SOLUK, lw=1.3)
for P in (A, B, C, H): nokta(ax, *P)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.35, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.35, C[1], "C", ha="left", va="center")
ax.text(H[0], -0.4, "H", ha="center", va="top", color=KIRMIZI)
ax.text(H[0] + 0.25, 3.0, "6", ha="left", va="center", color=KIRMIZI)
ax.text(2.0, -0.4, "x", ha="center", va="top")
ax.text(8.5, -0.4, "x + 5", ha="center", va="top")
ax.set_xlim(-1.2, 14.2); ax.set_ylim(-1.5, 7.2)
kaydet(fig, __file__)
