import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 35: [DE] // [BC], |AD| = 4, |DB| = 2, A(ADE) = 16. Ölçek: A = 60°, |AE| = 8/sin60 => A(ADE) = 16, A(ABC) = 36.
A = np.array([0.0, 0.0]); u = np.array([1.0, 0.0]); v = np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
ae = 8 / np.sin(np.radians(60))
# BC yatay olsun diye şekli döndür (A yukarıda kalır)
Bh, Ch = 6 * u, 1.5 * ae * v; th = -np.arctan2(*(Ch - Bh)[::-1])
R = lambda p: np.array([p[0] * np.cos(th) - p[1] * np.sin(th), p[0] * np.sin(th) + p[1] * np.cos(th)])
D, B = R(4 * u), R(6 * u); E, C = R(ae * v), R(1.5 * ae * v)
if A[1] < B[1]: A, B, C, D, E = [np.array([q[0], -q[1]]) for q in (A, B, C, D, E)]
alan = lambda P, Q, S: abs((Q - P)[0] * (S - P)[1] - (Q - P)[1] * (S - P)[0]) / 2
print("ADE", alan(A, D, E), "ABC", alan(A, B, C), "DBCE", alan(A, B, C) - alan(A, D, E))
fig, ax = sekil(5.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, D, E], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Polygon([D, B, C, E], closed=True, facecolor=SARI_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(D, E), color=MAVI, lw=2)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0], A[1] + 0.3, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1], "C", ha="left", va="center")
ax.text(D[0] - 0.3, D[1], "D", ha="right", va="center")
ax.text(E[0] + 0.3, E[1], "E", ha="left", va="center")
n = np.array([-1.0, 0.25]); n = n / np.linalg.norm(n) * 0.45
M1 = (A + D) / 2 + n; M2 = (D + B) / 2 + n
ax.text(*M1, "4", ha="center", va="center"); ax.text(*M2, "2", ha="center", va="center")
G = (A + D + E) / 3; ax.text(G[0], G[1] - 0.3, "16", ha="center", va="center", color=MAVI)
T = (D + B + C + E) / 4; ax.text(T[0], T[1], "?", ha="center", va="center", color=SARI, fontsize=16)
kaydet(fig, __file__)
