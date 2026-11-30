import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 35: A(ABC) = 60, BD = 4, DC = 6, EC = 2 AE. A(ADE) = 12.
B = np.array([0.0, 0.0]); C = np.array([10.0, 0.0]); A = np.array([3.0, 12.0])
D = np.array([4.0, 0.0]); E = A + (C - A) / 3
ar = lambda P, Q, R: abs((Q - P)[0] * (R - P)[1] - (Q - P)[1] * (R - P)[0]) / 2
print("ABC", ar(A, B, C), "ADE", ar(A, D, E))
fig, ax = sekil(4.6, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, D, E], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D, E), color=MAVI)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0], A[1] + 0.4, "A", ha="center", va="bottom")
ax.text(B[0] - 0.4, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(D[0], -0.5, "D", ha="center", va="top")
ax.text(E[0] + 0.45, E[1] + 0.1, "E", ha="left", va="bottom")
ax.text(2.0, -0.5, "4", ha="center", va="top"); ax.text(7.0, -0.5, "6", ha="center", va="top")
v = np.array([12.0, 7.0]) / np.hypot(12, 7)
m1 = (A + E) / 2 + 0.6 * v; m2 = (E + C) / 2 + 0.6 * v
ax.text(*m1, "k", ha="center", va="center"); ax.text(*m2, "2k", ha="center", va="center")
ax.set_xlim(-1.4, 11.6); ax.set_ylim(-1.6, 13.4)
kaydet(fig, __file__)
