import sys; sys.path.insert(0, "tools")
from cizim import *

# A 200°, B 290°, C 10°, D 120°: m(A) = 95°, m(C) = 85°, m(B) = 95°, m(D) = 85°.
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A, B, C, D = P(200), P(290), P(10), P(120)
def acisi(K, X, Y):
    a, b = X - K, Y - K; return np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))
print("A", acisi(A, D, B), "C", acisi(C, B, D), "B", acisi(B, A, C), "D", acisi(D, C, A))
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
aci(ax, A, D, B, r=0.8, ad="95°", renk=KIRMIZI)
aci(ax, C, B, D, r=0.8, ad="85°", renk=MAVI)
nokta(ax, *A, "A", dx=-0.65, dy=-0.3); nokta(ax, *B, "B", dx=0.1, dy=-0.55)
nokta(ax, *C, "C", dx=0.2, dy=0.05); nokta(ax, *D, "D", dx=-0.4, dy=0.25)
ax.set_xlim(-4.8, 4.8); ax.set_ylim(-4.6, 4.6)
kaydet(fig, __file__)
