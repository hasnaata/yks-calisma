import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 5. CD kirişi merkeze 3 uzakta, uzunluğu 8; AB kirişi merkeze 4 uzakta, uzunluğu 6.
O = np.array([0.0, 0.0]); L_ = lambda X, Y: np.linalg.norm(X - Y)
def kiris(aci_derece, d):
    t = np.radians(aci_derece); n = np.array([np.cos(t), np.sin(t)]); u = np.array([-n[1], n[0]])
    M = d * n; yari = np.sqrt(25 - d * d)
    return M - yari * u, M + yari * u, M
D, C, K = kiris(-90, 3)
A, B, Lm = kiris(50, 4)
print("AB", L_(A, B), "CD", L_(C, D), "OK", L_(O, K), "OL", L_(O, Lm))
def dik(M, P, k=0.38):
    u = (P - M) / L_(P, M); v = (O - M) / L_(O, M)
    ax.plot(*zip(M + k * u, M + k * u + k * v, M + k * v), color=YAZI, lw=1.3)

fig, ax = sekil(4.8, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 5, fill=False, color=YAZI, lw=2))
ax.plot(*zip(C, D), color=MAVI); ax.plot(*zip(A, B), color=YESIL)
ax.plot(*zip(O, K), color=MAVI, ls="--", lw=1.6); ax.plot(*zip(O, Lm), color=YESIL, ls="--", lw=1.6)
dik(K, D); dik(Lm, B)
nokta(ax, *O, "O", dx=-0.6, dy=0.1)
nokta(ax, *C, "C", dx=0.25, dy=-0.6); nokta(ax, *D, "D", dx=-0.65, dy=-0.6); nokta(ax, *K, "K", dx=-0.2, dy=-0.65)
nokta(ax, *A, "A", dx=0.2, dy=-0.2); nokta(ax, *B, "B", dx=-0.5, dy=0.25); nokta(ax, *Lm, "L", dx=0.2, dy=0.15)
ax.text(-0.4, -1.5, "3", color=MAVI, fontsize=15, ha="center", va="center")
ax.text(0.95, 1.75, "4", color=YESIL, fontsize=15, ha="center", va="center")
ax.text(-2.1, -3.85, "|CD| = 8", color=MAVI, fontsize=13, ha="center", va="center")
ax.text(-0.1, 3.3, "|AB| = 6", color=YESIL, fontsize=13, ha="center", va="center")
ax.set_xlim(-5.4, 5.6); ax.set_ylim(-5.4, 5.4)
kaydet(fig, __file__)
