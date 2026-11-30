import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 38: ABCD karesi (kenar 6) ve CEFG karesi (kenar 4); B, C, E doğrusal. A(BDF) = 18.
A, B, C, D = map(np.array, ([0, 6.], [0, 0.], [6, 0.], [6, 6.]))
E, F, G = np.array([10, 0.]), np.array([10, 4.]), np.array([6, 4.])
fig, ax = sekil(5.6, 3.8)
ax.add_patch(patches.Polygon([B, D, F], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=1))
for Q in ([A, B, C, D], [C, E, F, G]):
    ax.add_patch(patches.Polygon(Q, closed=True, facecolor="none", edgecolor=YAZI, lw=2.2, zorder=2))
ax.add_patch(patches.Polygon([B, D, F], closed=True, facecolor="none", edgecolor=MAVI, lw=2.2, zorder=3))
for Q, s, dx, dy in [(A, "A", -0.45, 0.3), (B, "B", -0.45, -0.3), (C, "C", 0, -0.5), (D, "D", 0.1, 0.45), (E, "E", 0.45, -0.3), (F, "F", 0.45, 0.3), (G, "G", -0.42, 0.3)]:
    ax.text(Q[0] + dx, Q[1] + dy, s, ha="center", va="center", fontsize=14)
ax.text(3, -0.55, "6", ha="center", va="center", fontsize=13)
ax.text(8, -0.55, "4", ha="center", va="center", fontsize=13)
ax.text(4.3, 3.0, "?", ha="center", va="center", fontsize=16, color=MAVI, fontweight="bold")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.9, 10.9); ax.set_ylim(-1.0, 6.8)
kaydet(fig, __file__)
