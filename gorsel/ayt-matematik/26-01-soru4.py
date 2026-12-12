import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 4. A 200°, B 320° (AB yayı 120°). C 50°, D 125°: iki çevre açı da 60° (x = 25).
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A, B, C, D = P(200), P(320), P(50), P(125)
fig, ax = sekil(4.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
for K, renk in ((C, KIRMIZI), (D, YESIL)):
    ax.plot(*zip(K, A), color=renk, lw=1.8); ax.plot(*zip(K, B), color=renk, lw=1.8)
aci(ax, C, A, B, r=0.9, renk=KIRMIZI); aci(ax, D, A, B, r=0.9, renk=YESIL)
nokta(ax, *A, "A", dx=-0.6, dy=-0.4); nokta(ax, *B, "B", dx=0.2, dy=-0.45)
nokta(ax, *C, "C", dx=0.15, dy=0.2); nokta(ax, *D, "D", dx=-0.55, dy=0.2)
ax.set_xlim(-4.7, 4.7); ax.set_ylim(-4.7, 4.7)
kaydet(fig, __file__)
