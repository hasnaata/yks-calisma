import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 33: B'de dik ABC üçgeni, |AB| = 15, |BC| = 10; BDEF karesi (D ∈ AB, E ∈ AC, F ∈ BC)  =>  kenar 6.
B = np.array([0.0, 0.0]); A = np.array([0.0, 15.0]); C = np.array([10.0, 0.0])
s = 15 * 10 / (15 + 10)
D = np.array([0.0, s]); E = np.array([s, s]); F = np.array([s, 0.0])
print("kenar", s, "E AC üzerinde:", abs(E[0] / 10 + E[1] / 15 - 1) < 1e-9)
fig, ax = sekil(4.6, 5.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([B, D, E, F], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(D, E, F), color=MAVI, lw=2.0)
r = 0.6
ax.plot([r, r, 0], [0, r, r], color=YAZI, lw=1.2)
ax.plot([E[0] - r, E[0] - r, E[0]], [E[1], E[1] - r, E[1] - r], color=MAVI, lw=1.1)
for P in (A, B, C, D, E, F): nokta(ax, *P)
ax.text(A[0] - 0.4, A[1], "A", ha="right", va="center")
ax.text(B[0] - 0.4, B[1] - 0.2, "B", ha="right", va="top")
ax.text(C[0] + 0.4, C[1], "C", ha="left", va="center")
ax.text(D[0] - 0.4, D[1], "D", ha="right", va="center")
ax.text(E[0] + 0.35, E[1] + 0.25, "E", ha="left", va="bottom")
ax.text(F[0], F[1] - 0.45, "F", ha="center", va="top")
# |AB| = 15 ve |BC| = 10 ölçü çizgileri
xo = -2.4
ax.annotate("", xy=(xo, 15), xytext=(xo, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(xo - 0.3, 7.5, "15", ha="right", va="center")
yo = -1.8
ax.annotate("", xy=(10, yo), xytext=(0, yo), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.text(5, yo - 0.3, "10", ha="center", va="top")
ax.set_xlim(-4.2, 11.5); ax.set_ylim(-3.6, 16.2)
kaydet(fig, __file__)
