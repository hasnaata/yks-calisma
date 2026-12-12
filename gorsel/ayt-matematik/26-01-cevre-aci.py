import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 4. A 230°, B 310°... AB yayı 100° olsun: A 220°, B 320°. C 100°'de (büyük yayda).
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A, B, C = P(220), P(320), P(100)
v1, v2 = A - C, B - C
print("ACB", np.degrees(np.arccos(v1 @ v2 / np.linalg.norm(v1) / np.linalg.norm(v2))))
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.add_patch(patches.Arc(O, 2 * r, 2 * r, theta1=220, theta2=320, color=MAVI, lw=5))
ax.plot(*zip(C, A), color=YAZI); ax.plot(*zip(C, B), color=YAZI)
ax.plot(*zip(O, A), color=YESIL, ls="--", lw=1.6); ax.plot(*zip(O, B), color=YESIL, ls="--", lw=1.6)
aci(ax, C, A, B, r=1.0, ad="50°", renk=KIRMIZI)
aci(ax, O, A, B, r=0.6, ad="100°", renk=YESIL)
nokta(ax, *O, "O", dx=-0.6, dy=0.05)
nokta(ax, *A, "A", dx=-0.55, dy=-0.4); nokta(ax, *B, "B", dx=0.2, dy=-0.4); nokta(ax, *C, "C", dx=-0.2, dy=0.25)
ax.text(*(P(270) * 1.13), "100°", color=MAVI, fontsize=14, ha="center", va="center")
ax.set_xlim(-4.6, 4.6); ax.set_ylim(-4.9, 4.7)
kaydet(fig, __file__)
