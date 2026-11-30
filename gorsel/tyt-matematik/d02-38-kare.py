import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 2, Soru 38: kenarı 8 olan ABCD karesi; |AE| = 2, E ∈ [AB], F ∈ [BC], [DE] ⊥ [EF].  A(DEF) = 25,5.
A = np.array([0.0, 0.0]); B = np.array([8.0, 0.0]); C = np.array([8.0, 8.0]); D = np.array([0.0, 8.0])
E = np.array([2.0, 0.0]); F = np.array([8.0, 1.5])
print("DE.EF", np.dot(D - E, F - E))
def dik(ax, k, u, w, r=0.6):
    u = (u - k) / np.linalg.norm(u - k) * r; w = (w - k) / np.linalg.norm(w - k) * r
    ax.plot(*zip(k + u, k + u + w, k + w), color=YAZI, lw=1.3)
fig, ax = sekil(4.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([D, E, F], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(D, E, F, D), color=MAVI, lw=1.8)
for P in (A, B, C, D): nokta(ax, *P)
nokta(ax, *E, renk=MAVI); nokta(ax, *F, renk=MAVI)
dik(ax, E, D, F)
ax.text(A[0] - 0.3, A[1] - 0.2, "A", ha="right", va="top")
ax.text(B[0] + 0.3, B[1] - 0.2, "B", ha="left", va="top")
ax.text(C[0] + 0.3, C[1] + 0.2, "C", ha="left", va="bottom")
ax.text(D[0] - 0.3, D[1] + 0.2, "D", ha="right", va="bottom")
ax.text(E[0], E[1] - 0.35, "E", ha="center", va="top", color=MAVI)
ax.text(F[0] + 0.3, F[1], "F", ha="left", va="center", color=MAVI)
ax.text(1.0, -0.35, "2", ha="center", va="top")
ax.text(4.0, 8.35, "8", ha="center", va="bottom")
ax.set_xlim(-1.2, 9.2); ax.set_ylim(-1.2, 9.2)
kaydet(fig, __file__)
