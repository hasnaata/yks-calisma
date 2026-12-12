import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 37: ABCD karesi, BCE eşkenar üçgeni karenin dışında. BAE = CDE = 15  =>  AED = 60 − 15 − 15 = 30.
a = 4.0
A = np.array([0.0, a]); B = np.array([0.0, 0.0]); C = np.array([a, 0.0]); D = np.array([a, a])
# BC alt kenar; eşkenar üçgen aşağıda (dışarıda)
E = np.array([a / 2, -a * np.sqrt(3) / 2])
def acı(P, Q, R):
    u, v = Q - P, R - P; return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))
print("AED", acı(E, A, D))
fig, ax = sekil(4.2, 4.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=SARI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.add_patch(patches.Polygon([B, C, E], closed=True, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2.2, zorder=1))
ax.plot(*zip(A, E), color=KIRMIZI, lw=2.0, zorder=3)
ax.plot(*zip(D, E), color=KIRMIZI, lw=2.0, zorder=3)
for P in (A, B, C, D, E): nokta(ax, *P)
ax.text(A[0] - 0.3, A[1] + 0.1, "A", ha="right", va="center")
ax.text(B[0] - 0.3, B[1] + 0.15, "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1] + 0.15, "C", ha="left", va="center")
ax.text(D[0] + 0.3, D[1] + 0.1, "D", ha="left", va="center")
ax.text(E[0], E[1] - 0.3, "E", ha="center", va="top")
aci(ax, E, D, A, r=1.1, renk=KIRMIZI)
ax.text(E[0], E[1] + 1.55, "x", color=KIRMIZI, ha="center", va="center", fontsize=14)
# dik açı işaretleri (kare)
r = 0.3
for K, P, Q in ((A, B, D), (B, A, C), (C, B, D), (D, C, A)):
    u = (P - K) / np.linalg.norm(P - K) * r; w = (Q - K) / np.linalg.norm(Q - K) * r
    ax.plot(*zip(K + u, K + u + w, K + w), color=YAZI, lw=1.0, zorder=4)
# eşkenar üçgenin eş kenarları: tek çentik
for X, Y in ((B, E), (C, E)):
    M = (X + Y) / 2; d = (Y - X) / np.linalg.norm(Y - X); n = np.array([-d[1], d[0]]) * 0.18
    ax.plot(*zip(M - n, M + n), color=YAZI, lw=1.4, zorder=4)
ax.set_xlim(-0.9, a + 0.9); ax.set_ylim(E[1] - 0.8, a + 0.6)
kaydet(fig, __file__)
