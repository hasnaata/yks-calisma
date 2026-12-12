import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 4. A, 50°'de; B, −20°'de: m(AOB) = 70° = m(AB yayı). Küçük yay mavi.
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A, B = P(50), P(-20)
fig, ax = sekil(4.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.add_patch(patches.Arc(O, 2 * r, 2 * r, theta1=-20, theta2=50, color=MAVI, lw=5))
ax.plot(*zip(O, A), color=YAZI); ax.plot(*zip(O, B), color=YAZI)
aci(ax, O, A, B, r=0.9, ad="70°", renk=KIRMIZI)
nokta(ax, *O, "O", dx=-0.55, dy=-0.1)
nokta(ax, *A, "A", dx=0.15, dy=0.2); nokta(ax, *B, "B", dx=0.2, dy=-0.45)
ax.text(*(P(15) * 1.22), "70°", color=MAVI, fontsize=14, ha="center", va="center")
ax.set_xlim(-4.5, 5.6); ax.set_ylim(-4.5, 4.6)
kaydet(fig, __file__)
