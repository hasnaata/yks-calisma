import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 37: 8 × 6 dikdörtgen kâğıt; B köşesi D'nin üstüne gelecek biçimde [EF] boyunca katlanır. |EF| = 7,5.
A = np.array([0.0, 0.0]); B = np.array([8.0, 0.0]); C = np.array([8.0, 6.0]); D = np.array([0.0, 6.0])
M = (B + D) / 2; u = np.array([6.0, 8.0]) / 10
E = M + (-M[1] / u[1]) * u; F = M + ((6 - M[1]) / u[1]) * u
print("E", E, "F", F, "EF", np.linalg.norm(F - E))
fig, ax = sekil(5.5, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=SARI_ACIK, edgecolor=YAZI, lw=2.2))
ax.plot(*zip(E, F), color=KIRMIZI, lw=2, ls="--")
for X in (A, B, C, D): nokta(ax, *X)
nokta(ax, *E, renk=KIRMIZI); nokta(ax, *F, renk=KIRMIZI)
ax.text(-0.25, -0.25, "A", ha="right", va="top"); ax.text(8.25, -0.25, "B", ha="left", va="top")
ax.text(8.25, 6.25, "C", ha="left", va="bottom"); ax.text(-0.25, 6.25, "D", ha="right", va="bottom")
ax.text(E[0], -0.3, "E", ha="center", va="top", color=KIRMIZI); ax.text(F[0], 6.3, "F", ha="center", va="bottom", color=KIRMIZI)
ax.text(4.9, -0.3, "8", ha="center", va="top"); ax.text(8.3, 3.0, "6", ha="left", va="center")
ax.text(3.55, 3.3, "?", ha="center", va="center", color=KIRMIZI, fontsize=15)
ax.annotate("", xy=(0.55, 5.45), xytext=(7.45, 0.55), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.3, connectionstyle="arc3,rad=-0.25"))
ax.set_xlim(-1.0, 9.0); ax.set_ylim(-1.0, 7.0)
kaydet(fig, __file__)
