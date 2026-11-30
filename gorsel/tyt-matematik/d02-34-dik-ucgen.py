import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 34: A'da dik açı, [AH] ⊥ [BC], |BH| = 4, tan(ACB) = 1/2  =>  |AH| = 8, |HC| = 16.
B = np.array([0.0, 0.0]); H = np.array([4.0, 0.0]); C = np.array([20.0, 0.0]); A = np.array([4.0, 8.0])
print("AB.AC", np.dot(B - A, C - A), "tanC", A[1] / (C[0] - A[0]))
def dik(ax, k, u, w, r=0.8):
    u = (u - k) / np.linalg.norm(u - k) * r; w = (w - k) / np.linalg.norm(w - k) * r
    ax.plot(*zip(k + u, k + u + w, k + w), color=YAZI, lw=1.3)
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *H, renk=KIRMIZI)
dik(ax, A, B, C); dik(ax, H, C, A)
ax.text(A[0], A[1] + 0.4, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(H[0], H[1] - 0.5, "H", ha="center", va="top", color=KIRMIZI)
ax.text(2.0, -0.5, "4", ha="center", va="top")
aci(ax, C, B, A, r=3.0, ad="", renk=MAVI)
ax.text(C[0] - 4.2, 0.6, "α", ha="center", va="center", color=MAVI, fontsize=14)
ax.set_xlim(-1.5, 21.5); ax.set_ylim(-1.6, 9.6)
kaydet(fig, __file__)
