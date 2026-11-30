import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 38: paralelkenar ABCD, E ∈ [BC], |EC| = 2|BE|. A(ABE) = 5 -> A(ABCD) = 30, A(AED) = 15.
A = np.array([0, 0.]); B = np.array([8, 0.]); D = np.array([2.5, 3.75]); C = B + D
E = B + (C - B) / 3
cr = lambda P, Q, R: abs((Q - P)[0] * (R - P)[1] - (Q - P)[1] * (R - P)[0]) / 2
print("ABE/ABCD", cr(A, B, E) / (2 * cr(A, B, C)), "AED/ABCD", cr(A, E, D) / (2 * cr(A, B, C)))
fig, ax = sekil(6, 3.2)
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor="none", edgecolor=YAZI, lw=2.2, zorder=3))
ax.add_patch(patches.Polygon([A, E, D], closed=True, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6, zorder=1))
ax.add_patch(patches.Polygon([A, B, E], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6, zorder=1))
nokta(ax, *E, "")
for P, s, dx, dy in [(A, "A", -0.35, -0.2), (B, "B", 0.3, -0.25), (C, "C", 0.35, 0.2), (D, "D", -0.35, 0.2), (E, "E", 0.4, -0.05)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
g = (A + B + E) / 3; ax.text(g[0] + 0.6, g[1] - 0.05, "5", ha="center", va="center", color=MAVI, fontsize=13)
g = (A + E + D) / 3; ax.text(g[0], g[1], "?", ha="center", va="center", color=SARI, fontsize=15)
ax.text(*(B + (E - B) / 2 + np.array([0.45, -0.1])), "k", ha="center", va="center")
ax.text(*(E + (C - E) / 2 + np.array([0.45, -0.1])), "2k", ha="center", va="center")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.8, C[0] + 0.9); ax.set_ylim(-0.7, C[1] + 0.6)
kaydet(fig, __file__)
