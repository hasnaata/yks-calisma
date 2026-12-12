import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 35: A(0,0) dik açı, B(24,0), C(0,7); |BC| = 25; iç teğet çember merkezi (3,3), r = 3.
A = np.array([0., 0.]); B = np.array([24., 0.]); C = np.array([0., 7.]); I = np.array([3., 3.])
fig, ax = sekil(6, 2.6); ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.add_patch(patches.Circle(I, 3, fill=False, color=MAVI, lw=1.8))
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *I, renk=MAVI)
ax.plot([3, 3], [3, 0], color=KIRMIZI, lw=1.6); ax.text(3.3, 1.5, "3", ha="left", va="center", color=KIRMIZI)
s = 0.6; ax.plot([s, s, 0], [0, s, s], color=YAZI, lw=1.2)
ax.text(-0.4, -0.2, "A", ha="right", va="top"); ax.text(24.4, -0.2, "B", ha="left", va="top"); ax.text(-0.4, 7.2, "C", ha="right", va="bottom")
ax.text(12.6, 4.2, "25", ha="center", va="bottom")
ax.set_xlim(-1.6, 25.6); ax.set_ylim(-1.4, 8.6)
kaydet(fig, __file__)
