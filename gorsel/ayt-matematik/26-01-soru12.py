import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 4. [AC] çap: A 180°, C 0°. B −56°'de: m(CAB) = 28°. D 100°'de. m(ADB) = m(ACB) = 62°.
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A, C, B, D = P(180), P(0), P(-56), P(100)
def acisi(K, X, Y):
    a, b = X - K, Y - K; return np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))
print("CAB", acisi(A, C, B), "ACB", acisi(C, A, B), "ADB", acisi(D, A, B))
fig, ax = sekil(4.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, C), color=MAVI)
ax.plot(*zip(A, B, C), color=YAZI)
ax.plot(*zip(A, D, B), color=YAZI)
aci(ax, A, C, B, r=1.3, ad="28°", renk=KIRMIZI)
aci(ax, D, A, B, r=0.8, ad="?", renk=MAVI)
nokta(ax, *O, "O", dx=-0.2, dy=0.25)
nokta(ax, *A, "A", dx=-0.65, dy=-0.15); nokta(ax, *C, "C", dx=0.2, dy=-0.1)
nokta(ax, *B, "B", dx=0.15, dy=-0.5); nokta(ax, *D, "D", dx=-0.3, dy=0.25)
ax.set_xlim(-4.8, 4.8); ax.set_ylim(-4.7, 4.7)
kaydet(fig, __file__)
