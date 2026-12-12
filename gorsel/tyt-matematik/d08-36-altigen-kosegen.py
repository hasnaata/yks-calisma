import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 36: düzgün altıgen ABCDEF; [AC] ve [AD] köşegenleri. BAC = 30, BAD = 60  =>  CAD = 30.
s = 3.0
ang = [180, 240, 300, 0, 60, 120]  # A, B, C, D, E, F
V = {k: s * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]) for k, a in zip("ABCDEF", ang)}
A, C, D = V["A"], V["C"], V["D"]
def acı(P, Q, R):
    a, b = Q - P, R - P; return np.degrees(np.arccos(np.dot(a, b) / np.linalg.norm(a) / np.linalg.norm(b)))
print("CAD", acı(A, C, D))
fig, ax = sekil(5, 4.4)
ax.add_patch(patches.Polygon([V[k] for k in "ABCDEF"], closed=True, facecolor=YESIL_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot(*zip(A, C), color=MAVI, lw=2.0, zorder=3)
ax.plot(*zip(A, D), color=KIRMIZI, lw=2.0, zorder=3)
for P in V.values(): nokta(ax, *P)
off = {"A": (-0.42, 0), "B": (-0.3, -0.35), "C": (0.3, -0.35), "D": (0.42, 0), "E": (0.3, 0.35), "F": (-0.3, 0.35)}
for k, P in V.items():
    ax.text(P[0] + off[k][0], P[1] + off[k][1], k, ha="center", va="center", fontsize=14)
aci(ax, A, C, D, r=1.6, renk=KIRMIZI)
m = A + 2.15 * np.array([np.cos(np.radians(-15)), np.sin(np.radians(-15))])
ax.text(m[0], m[1], "x", color=KIRMIZI, fontsize=14, ha="center", va="center")
# eş kenar çentikleri
ks = "ABCDEF"
for i in range(6):
    P, Q = V[ks[i]], V[ks[(i + 1) % 6]]
    M = (P + Q) / 2; d = (Q - P) / np.linalg.norm(Q - P); n = np.array([-d[1], d[0]]) * 0.18
    ax.plot(*zip(M - n, M + n), color=YAZI, lw=1.4, zorder=4)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-3.9, 3.9); ax.set_ylim(-3.2, 3.2)
kaydet(fig, __file__)
