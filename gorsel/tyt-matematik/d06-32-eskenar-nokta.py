import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 32: eşkenar ABC, iç noktası P'nin BC, AC, AB'ye uzaklıkları 2, 3, 4  =>  yükseklik 9, kenar 6√3, alan 27√3.
s = 6 * np.sqrt(3)
B = np.array([0.0, 0.0]); C = np.array([s, 0.0]); A = np.array([s / 2, 9.0])
P = np.array([10 / np.sqrt(3), 2.0])
def ayak(P, X, Y):
    d = (Y - X) / np.linalg.norm(Y - X)
    return X + np.dot(P - X, d) * d
D, E, F = ayak(P, B, C), ayak(P, A, C), ayak(P, A, B)
print("PD", np.linalg.norm(P - D), "PE", np.linalg.norm(P - E), "PF", np.linalg.norm(P - F))
def dik(ax, k, u, w, r=0.45):
    u = (u - k) / np.linalg.norm(u - k) * r; w = (w - k) / np.linalg.norm(w - k) * r
    ax.plot(*zip(k + u, k + u + w, k + w), color=YAZI, lw=1.1)
fig, ax = sekil(5.2, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
for Q in (D, E, F): ax.plot(*zip(P, Q), color=KIRMIZI, lw=1.8, ls="--")
dik(ax, D, C, P); dik(ax, E, C, P); dik(ax, F, B, P)
for Q in (A, B, C): nokta(ax, *Q)
nokta(ax, *P, renk=KIRMIZI)
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.35, B[1], "B", ha="right", va="center")
ax.text(C[0] + 0.35, C[1], "C", ha="left", va="center")
ax.text(P[0] - 0.25, P[1] + 0.25, "P", ha="right", va="bottom", color=KIRMIZI)
ax.text(P[0] + 0.3, (P[1] + D[1]) / 2, "2", ha="left", va="center")
m = (P + E) / 2; ax.text(m[0] + 0.05, m[1] + 0.35, "3", ha="center", va="bottom")
m = (P + F) / 2; ax.text(m[0], m[1] + 0.4, "4", ha="center", va="bottom")
# eşkenar: her kenarda bir çentik
for X, Y in ((A, B), (B, C), (C, A)):
    M = (X + Y) / 2; d = (Y - X) / np.linalg.norm(Y - X); n = np.array([-d[1], d[0]]) * 0.3
    ax.plot(*zip(M - n, M + n), color=YAZI, lw=1.4)
ax.set_xlim(-1.2, s + 1.2); ax.set_ylim(-0.8, 10.0)
kaydet(fig, __file__)
