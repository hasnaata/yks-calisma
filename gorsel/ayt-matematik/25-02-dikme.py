import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 5, O(0, 0); AB kirişi y = −3 doğrusu üzerinde: A(−4, −3), B(4, −3), H(0, −3). |OH| = 3, |AH| = |HB| = 4.
O = np.array([0.0, 0.0]); A = np.array([-4.0, -3.0]); B = np.array([4.0, -3.0]); H = (A + B) / 2
L = lambda X, Y: np.linalg.norm(X - Y)
print("OA", L(O, A), "OB", L(O, B), "AH", L(A, H), "HB", L(H, B), "OH", L(O, H))

def centik(P, Q, renk, n=1):
    M = (P + Q) / 2; u = (Q - P) / L(P, Q); v = np.array([-u[1], u[0]])
    for i in range(n):
        c = M + (i - (n - 1) / 2) * 0.18 * u
        ax.plot(*zip(c - 0.2 * v, c + 0.2 * v), color=renk, lw=1.6)

fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 5, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, B), color=YAZI)
ax.plot(*zip(O, H), color=KIRMIZI)
ax.plot(*zip(O, B), color=YESIL)
k = 0.4
ax.plot([k, k, 0], [-3, -3 + k, -3 + k], color=YAZI, lw=1.3)
centik(A, H, MAVI); centik(H, B, MAVI)
nokta(ax, *O, "O", dx=-0.55, dy=0.15)
nokta(ax, *A, "A", dx=-0.6, dy=-0.5); nokta(ax, *B, "B", dx=0.2, dy=-0.5); nokta(ax, *H, "H", dx=-0.2, dy=-0.65)
ax.text(-0.45, -1.5, "d", color=KIRMIZI, fontsize=16, ha="center", va="center", style="italic")
ax.text(2.35, -1.05, "r", color=YESIL, fontsize=16, ha="center", va="center", style="italic")
ax.set_xlim(-5.4, 5.4); ax.set_ylim(-5.4, 5.4)
kaydet(fig, __file__)
