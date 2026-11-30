import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 34: B'de dik açı, |AB| = 6, |BC| = 12, D ∈ [BC], |AD| = |DC|  =>  |BD| = 4,5, |DC| = 7,5.
B = np.array([0.0, 0.0]); A = np.array([0.0, 6.0]); C = np.array([12.0, 0.0]); D = np.array([4.5, 0.0])
print("AD", np.linalg.norm(A - D), "DC", np.linalg.norm(C - D))
def dik(ax, k, u, w, r=0.6):
    u = (u - k) / np.linalg.norm(u - k) * r; w = (w - k) / np.linalg.norm(w - k) * r
    ax.plot(*zip(k + u, k + u + w, k + w), color=YAZI, lw=1.3)
def cizik(ax, P, Q, n=2, L=0.25):
    M = (P + Q) / 2; u = (Q - P) / np.linalg.norm(Q - P); v = np.array([-u[1], u[0]])
    for i in range(n):
        c = M + (i - (n - 1) / 2) * 0.22 * u
        ax.plot(*zip(c - L * v, c + L * v), color=YAZI, lw=1.4)
fig, ax = sekil(5.8, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, D, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI); ax.plot(*zip(A, D), color=YAZI)
for P in (A, B, C, D): nokta(ax, *P)
dik(ax, B, A, C); cizik(ax, A, D); cizik(ax, D, C)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.35, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.35, C[1], "C", ha="left", va="center")
ax.text(D[0], D[1] - 0.35, "D", ha="center", va="top")
ax.text(-0.35, 3.0, "6", ha="right", va="center")
ax.text(8.25, 0.35, "x", ha="center", va="bottom", color=KIRMIZI, fontsize=14)
ax.annotate("", xy=(C[0], -1.4), xytext=(B[0], -1.4), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(6.0, -1.55, "12", ha="center", va="top")
ax.set_xlim(-1.2, 13.2); ax.set_ylim(-2.5, 7.0)
kaydet(fig, __file__)
