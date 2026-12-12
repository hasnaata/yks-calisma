import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 4. A 235°, B 345°: m(AOB) = 110°. C 110°'de, büyük yayda. m(ACB) = 55°.
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A, B, C = P(235), P(345), P(110)
fig, ax = sekil(4.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.plot(*zip(O, A), color=YAZI); ax.plot(*zip(O, B), color=YAZI)
ax.plot(*zip(C, A), color=YAZI); ax.plot(*zip(C, B), color=YAZI)
aci(ax, O, A, B, r=0.6, ad="110°", renk=KIRMIZI)
aci(ax, C, A, B, r=0.9, ad="?", renk=MAVI)
nokta(ax, *O, "O", dx=-0.3, dy=0.3)
nokta(ax, *A, "A", dx=-0.5, dy=-0.5); nokta(ax, *B, "B", dx=0.2, dy=-0.4); nokta(ax, *C, "C", dx=-0.3, dy=0.25)
ax.set_xlim(-4.6, 4.8); ax.set_ylim(-4.7, 4.7)
kaydet(fig, __file__)
