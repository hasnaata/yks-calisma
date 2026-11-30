import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 32: |AB| = 10, |AC| = 8, A = 60. |AD| = 4 (AB üzerinde), |AE| = 5 (AC üzerinde). AED = ABC; |DB| = 6.
A = np.array([0, 0.]); u = np.array([1, 0.]); w = np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
B = A + 10 * u; C = A + 8 * w; D = A + 4 * u; E = A + 5 * w
def acı(P, Q, R):
    a, b = Q - P, R - P; return np.degrees(np.arccos(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)))
print("AED", acı(E, A, D), "ABC", acı(B, A, C))
fig, ax = sekil(6, 4.2)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot(*zip(D, E), color=MAVI, lw=2.2, zorder=3)
for P, s, dx, dy in [(A, "A", -0.4, -0.15), (B, "B", 0.4, -0.15), (C, "C", 0, 0.42), (D, "D", 0, -0.45), (E, "E", -0.42, 0.15)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
aci(ax, E, A, D, r=0.55, ad="α", renk=KIRMIZI)
aci(ax, B, A, C, r=0.9, ad="α", renk=KIRMIZI)
ax.text(2, -0.45, "4", ha="center", va="center"); ax.text(7, -0.45, "?", ha="center", va="center", color=KIRMIZI, fontsize=14)
n = np.array([-np.sin(np.radians(60)), np.cos(np.radians(60))])
for t, s in [(2.5, "5"), (6.5, "3")]:
    p = A + t * w + 0.42 * n; ax.text(*p, s, ha="center", va="center")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.9, 10.9); ax.set_ylim(-0.9, C[1] + 0.8)
kaydet(fig, __file__)
