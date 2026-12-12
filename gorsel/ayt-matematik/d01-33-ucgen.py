import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 33: B(0,0), C(21,0), A(6,8): |AB| = 10, |AC| = 17, |BC| = 21.
B = np.array([0., 0.]); C = np.array([21., 0.]); A = np.array([6., 8.]); H = np.array([6., 0.])
uz = lambda P, Q: float(np.linalg.norm(P - Q)); print(uz(A, B), uz(A, C), uz(B, C))
fig, ax = sekil(6, 3.4); ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
for P in (A, B, C): nokta(ax, *P)
ax.text(A[0], A[1] + 0.45, "A", ha="center", va="bottom"); ax.text(-0.4, -0.2, "B", ha="right", va="top"); ax.text(21.4, -0.2, "C", ha="left", va="top")
ax.text(2.2, 4.6, "10", ha="right", va="center"); ax.text(14.6, 4.7, "17", ha="left", va="center"); ax.text(10.5, -0.5, "21", ha="center", va="top")
ax.set_xlim(-1.5, 22.5); ax.set_ylim(-2.0, 9.6)
kaydet(fig, __file__)
