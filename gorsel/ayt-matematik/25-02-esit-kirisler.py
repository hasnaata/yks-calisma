import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 5. AB kirişi merkeze 3 birim uzakta (K), CD kirişi de merkeze 3 birim uzakta (L); ikisinin de uzunluğu 8.
O = np.array([0.0, 0.0]); L_ = lambda X, Y: np.linalg.norm(X - Y)
def kiris(aci_derece, d):
    t = np.radians(aci_derece); n = np.array([np.cos(t), np.sin(t)]); u = np.array([-n[1], n[0]])
    M = d * n; yari = np.sqrt(25 - d * d)
    return M - yari * u, M + yari * u, M
D, C, K = kiris(-90, 3)        # yatay alt kiriş: C solda, D sağda
A, B, Lm = kiris(40, 3)        # sağ üstte eğik kiriş
print("AB", L_(A, B), "CD", L_(C, D), "OK", L_(O, K), "OL", L_(O, Lm))

def centik(P, Q, renk, n=1):
    M = (P + Q) / 2; u = (Q - P) / L_(P, Q); v = np.array([-u[1], u[0]])
    for i in range(n):
        c = M + (i - (n - 1) / 2) * 0.2 * u
        ax.plot(*zip(c - 0.2 * v, c + 0.2 * v), color=renk, lw=1.6)
def dik(M, P, k=0.38):
    u = (P - M) / L_(P, M); v = (O - M) / L_(O, M)
    ax.plot(*zip(M + k * u, M + k * u + k * v, M + k * v), color=YAZI, lw=1.3)

fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 5, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, B), color=MAVI); ax.plot(*zip(C, D), color=MAVI)
ax.plot(*zip(O, K), color=KIRMIZI); ax.plot(*zip(O, Lm), color=KIRMIZI)
dik(K, D); dik(Lm, B)
centik(O, K, KIRMIZI, 2); centik(O, Lm, KIRMIZI, 2)
centik(C, K, MAVI); centik(K, D, MAVI); centik(A, Lm, MAVI); centik(Lm, B, MAVI)
nokta(ax, *O, "O", dx=-0.6, dy=0.1)
nokta(ax, *C, "C", dx=0.25, dy=-0.6); nokta(ax, *D, "D", dx=-0.65, dy=-0.6); nokta(ax, *K, "K", dx=-0.2, dy=-0.65)
nokta(ax, *A, "A", dx=0.2, dy=-0.4); nokta(ax, *B, "B", dx=-0.1, dy=0.25); nokta(ax, *Lm, "L", dx=0.2, dy=0.1)
ax.set_xlim(-5.4, 5.6); ax.set_ylim(-5.4, 5.4)
kaydet(fig, __file__)
