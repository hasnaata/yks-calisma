import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 32: B(0,0), C(7,0), D(10,0), A(0,3), E(10,7). |AB| = |CD| = 3, |BC| = |DE| = 7.
B = np.array([0., 0.]); C = np.array([7., 0.]); D = np.array([10., 0.]); A = np.array([0., 3.]); E = np.array([10., 7.])
fig, ax = sekil(5.6, 4.4); ax.set_aspect("equal"); ax.axis("off")
ax.fill(*zip(A, C, E), color=SARI_ACIK, zorder=0)
ax.plot(*zip(B, D), color=YAZI); ax.plot(*zip(B, A), color=YAZI); ax.plot(*zip(D, E), color=YAZI)
ax.plot(*zip(A, C), color=MAVI); ax.plot(*zip(C, E), color=MAVI); ax.plot(*zip(A, E), color=MAVI)
for P in (A, B, C, D, E): nokta(ax, *P)
s = 0.45
ax.plot([s, s, 0], [0, s, s], color=YAZI, lw=1.2); ax.plot([10 - s, 10 - s, 10], [0, s, s], color=YAZI, lw=1.2)
ax.text(-0.3, 3.1, "A", ha="right", va="center"); ax.text(-0.3, -0.2, "B", ha="right", va="top")
ax.text(7, -0.35, "C", ha="center", va="top"); ax.text(10.3, -0.2, "D", ha="left", va="top"); ax.text(10.3, 7.1, "E", ha="left", va="center")
ax.text(-0.35, 1.5, "3", ha="right", va="center"); ax.text(3.5, -0.35, "7", ha="center", va="top")
ax.text(8.5, -0.35, "3", ha="center", va="top"); ax.text(10.35, 3.5, "7", ha="left", va="center")
ax.set_xlim(-1.2, 11.2); ax.set_ylim(-1.2, 7.8)
kaydet(fig, __file__)
