import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 32: [AB] ∥ [CD], [AD] ile [BC] E'de kesişiyor; |AB| = 6, |CD| = 9, |AD| = 20  =>  |AE| = 8, |ED| = 12.
h = np.sqrt(48)
A = np.array([0.0, h]); B = np.array([6.0, h])
E = np.array([4.0, 0.0])
k = 9 / 6
D = E + (E - A) * k; C = E + (E - B) * k
print("AE", np.linalg.norm(E - A), "ED", np.linalg.norm(D - E), "AD", np.linalg.norm(D - A), "CD", np.linalg.norm(D - C))
fig, ax = sekil(5.0, 5.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, E], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.add_patch(patches.Polygon([C, D, E], closed=True, facecolor=SARI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B), color=MAVI); ax.plot(*zip(C, D), color=MAVI)
ax.plot(*zip(A, D), color=YAZI); ax.plot(*zip(B, C), color=YAZI)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0] - 0.35, A[1] + 0.1, "A", ha="right", va="center")
ax.text(B[0] + 0.35, B[1] + 0.1, "B", ha="left", va="center")
ax.text(C[0] - 0.35, C[1], "C", ha="right", va="center")
ax.text(D[0] + 0.35, D[1], "D", ha="left", va="center")
ax.text(E[0] + 0.45, E[1], "E", ha="left", va="center")
ax.text((A[0] + B[0]) / 2, A[1] + 0.35, "6", ha="center", va="bottom")
ax.text((C[0] + D[0]) / 2, C[1] - 0.4, "9", ha="center", va="top")
# paralellik okları
for P, Q in ((A, B), (C, D)):
    M = (P + Q) / 2
    ax.annotate("", xy=M + [0.35, 0], xytext=M - [0.35, 0], arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.4))
ax.set_xlim(-1.8, 12.0); ax.set_ylim(-12.2, 8.4)
kaydet(fig, __file__)
