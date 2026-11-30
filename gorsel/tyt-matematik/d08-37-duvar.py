import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 37: dikdörtgen duvar ABCD; E ∈ [DC], |DE| = 1,8 m, |EC| = 3,2 m, AEB = 90. AD = 2,4 m; A(AEB) = 6 m².
A = np.array([0, 0.]); B = np.array([5, 0.]); C = np.array([5, 2.4]); D = np.array([0, 2.4]); E = np.array([1.8, 2.4])
print("AEB", np.degrees(np.arccos(np.dot(A - E, B - E) / np.linalg.norm(A - E) / np.linalg.norm(B - E))))
fig, ax = sekil(6, 3.4)
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=SARI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.add_patch(patches.Polygon([A, E, B], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2.0, zorder=2))
u = (A - E) / np.linalg.norm(A - E) * 0.28; v = (B - E) / np.linalg.norm(B - E) * 0.28
ax.plot(*zip(E + u, E + u + v, E + v), color=MAVI, lw=1.4, zorder=3)
for P, s, dx, dy in [(A, "A", -0.22, -0.18), (B, "B", 0.22, -0.18), (C, "C", 0.22, 0.18), (D, "D", -0.22, 0.18), (E, "E", 0, 0.25)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
ax.text(0.9, 2.62, "1,8 m", ha="center", va="center", fontsize=12)
ax.text(3.4, 2.62, "3,2 m", ha="center", va="center", fontsize=12)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.5, 5.5); ax.set_ylim(-0.4, 2.85)
kaydet(fig, __file__)
