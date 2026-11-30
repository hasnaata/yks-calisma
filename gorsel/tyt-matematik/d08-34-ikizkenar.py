import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 34: |AB| = |AC|, D ∈ [BC], |AD| = |DC|, BAD = 48. B = C = 44, DAC = 44.
B = np.array([0, 0.]); C = np.array([10, 0.])
A = np.array([5, 5 * np.tan(np.radians(44))])
D = np.array([10 - 5 / np.cos(np.radians(44)) * 1.0, 0.])  # |DC| = |AD|: D, AC'nin orta dikmesi üzerinde
D = np.array([C[0] - (np.linalg.norm(A - C) / 2) / np.cos(np.radians(44)), 0.])
def acı(P, Q, R):
    a, b = Q - P, R - P; return np.degrees(np.arccos(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)))
print("BAD", acı(A, B, D), "AD", np.linalg.norm(A - D), "DC", np.linalg.norm(C - D), "AB", np.linalg.norm(A - B), "AC", np.linalg.norm(A - C))
fig, ax = sekil(6, 3.6)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot(*zip(A, D), color=MAVI, lw=2.0, zorder=3)
for P, s, dx, dy in [(A, "A", 0, 0.42), (B, "B", -0.4, -0.15), (C, "C", 0.4, -0.15), (D, "D", 0, -0.45)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
def centik(P, Q, k=1, renk=YAZI):
    M = (P + Q) / 2; d = (Q - P) / np.linalg.norm(Q - P); n = np.array([-d[1], d[0]])
    for i in range(k):
        o = M + (i - (k - 1) / 2) * 0.22 * d
        ax.plot(*zip(o - 0.2 * n, o + 0.2 * n), color=renk, lw=1.8, zorder=4)
centik(A, B, 1); centik(A, C, 1); centik(A, D, 2, MAVI); centik(D, C, 2, MAVI)
aci(ax, A, B, D, r=1.0, ad="48°", renk=YAZI)
aci(ax, C, A, B, r=1.0, ad="x", renk=KIRMIZI)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.8, 10.8); ax.set_ylim(-0.9, A[1] + 0.8)
kaydet(fig, __file__)
