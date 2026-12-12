import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 34: |AB| = 13, |AC| = 20, |BC| = 21, [AH] ⊥ [BC]  =>  |BH| = 5, |AH| = 12, alan 126.
B = np.array([0.0, 0.0]); C = np.array([21.0, 0.0]); H = np.array([5.0, 0.0]); A = np.array([5.0, 12.0])
print("AB", np.linalg.norm(A - B), "AC", np.linalg.norm(A - C))
def dik(ax, k, u, w, r=0.8):
    u = (u - k) / np.linalg.norm(u - k) * r; w = (w - k) / np.linalg.norm(w - k) * r
    ax.plot(*zip(k + u, k + u + w, k + w), color=YAZI, lw=1.3)
fig, ax = sekil(6, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8, ls="--")
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *H, renk=KIRMIZI)
dik(ax, H, C, A)
ax.text(A[0], A[1] + 0.4, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(H[0], H[1] - 0.5, "H", ha="center", va="top", color=KIRMIZI)
ax.text(1.7, 6.6, "13", ha="center", va="center")
ax.text(13.9, 6.9, "20", ha="center", va="center")
ax.annotate("", xy=C + [0, -1.5], xytext=B + [0, -1.5], arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(10.5, -1.8, "21", ha="center", va="top")
ax.set_xlim(-1.5, 22.5); ax.set_ylim(-3.0, 13.4)
kaydet(fig, __file__)
