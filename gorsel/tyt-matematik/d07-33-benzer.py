import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 33: m(ADE) = m(ACB); AD = 4, DB = 5, AE = 3; EC = 9 (AC = 12). A açısı 60 derece seçildi.
A = np.array([0, 0.]); u = np.array([1, 0.]); w = np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
B = A + 9 * u; C = A + 12 * w; D = A + 4 * u; E = A + 3 * w
def acı(P, Q, R):
    a, b = Q - P, R - P; return np.degrees(np.arccos(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)))
print("ADE", acı(D, A, E), "ACB", acı(C, A, B))
fig, ax = sekil(5.2, 5)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot([D[0], E[0]], [D[1], E[1]], color=KIRMIZI, lw=2.2, zorder=3)
for P in (D, E): nokta(ax, *P)
for P, s, dx, dy in [(A, "A", -0.45, -0.2), (B, "B", 0.45, -0.2), (C, "C", 0, 0.45), (D, "D", 0, -0.5), (E, "E", -0.45, 0.2)]:
    ax.text(P[0] + dx, P[1] + dy, s, ha="center", va="center", fontsize=14)
aci(ax, D, A, E, r=0.7, renk=YESIL)
aci(ax, C, A, B, r=1.0, renk=YESIL)
ax.text(2, -0.5, "4", ha="center", fontsize=13, va="center")
ax.text(6.5, -0.5, "5", ha="center", fontsize=13, va="center")
n = np.array([-w[1], w[0]])
for t, s in [(1.5, "3"), (7.5, "?")]:
    q = A + t * w + 0.45 * n; ax.text(q[0], q[1], s, ha="center", va="center", fontsize=14, color=KIRMIZI if s == "?" else YAZI, fontweight="bold" if s == "?" else "normal")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1, 10); ax.set_ylim(-1, 11.3)
kaydet(fig, __file__)
