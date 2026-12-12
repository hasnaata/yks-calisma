import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 37: |AB| = 15, |AD| = 10, cos A = 0,6; [DE] ⊥ [AB] (|DE| = 8), [BF] ⊥ [AD] (|BF| = 12). Alan 120.
A = np.array([0.0, 0.0]); B = np.array([15.0, 0.0]); D = np.array([6.0, 8.0]); C = B + D
E = np.array([6.0, 0.0]); F = 9 * np.array([0.6, 0.8])
print("DE", np.linalg.norm(D - E), "BF", np.linalg.norm(B - F), "BF.AD", np.dot(B - F, D - A))
def dik(ax, k, u, w, r=0.7):
    u = (u - k) / np.linalg.norm(u - k) * r; w = (w - k) / np.linalg.norm(w - k) * r
    ax.plot(*zip(k + u, k + u + w, k + w), color=YAZI, lw=1.3)
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=YESIL_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(D, E), color=KIRMIZI, lw=1.8, ls="--")
ax.plot(*zip(B, F), color=MAVI, lw=1.8, ls="--")
for P in (A, B, C, D): nokta(ax, *P)
nokta(ax, *E, renk=KIRMIZI); nokta(ax, *F, renk=MAVI)
dik(ax, E, B, D); dik(ax, F, A, B, r=0.5)
ax.text(A[0] - 0.4, A[1] - 0.3, "A", ha="right", va="center")
ax.text(B[0] + 0.4, B[1] - 0.3, "B", ha="left", va="center")
ax.text(C[0] + 0.4, C[1] + 0.2, "C", ha="left", va="center")
ax.text(D[0] - 0.3, D[1] + 0.4, "D", ha="center", va="bottom")
ax.text(E[0], E[1] - 0.5, "E", ha="center", va="top", color=KIRMIZI)
ax.text(F[0] - 0.45, F[1] - 0.2, "F", ha="right", va="center", color=MAVI)
ax.text(6.4, 3.6, "8", ha="left", va="center", color=KIRMIZI)
ax.text(10.6, 3.9, "12", ha="center", va="center", color=MAVI)
ax.set_xlim(-1.5, 22.5); ax.set_ylim(-1.5, 9.4)
kaydet(fig, __file__)
