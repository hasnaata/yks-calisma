import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 5. AB yatay (y = −3), CD dikey (x = 3); |AB| = |CD| = 8. K ve L orta noktalar: K(0, −3), L(3, 0). |KL| = 3√2.
O = np.array([0.0, 0.0]); A = np.array([-4.0, -3.0]); B = np.array([4.0, -3.0]); C = np.array([3.0, 4.0]); D = np.array([3.0, -4.0])
K = (A + B) / 2; L = (C + D) / 2
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 5, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, B), color=MAVI); ax.plot(*zip(C, D), color=MAVI)
ax.plot(*zip(K, L), color=KIRMIZI)
k = 0.35
ax.plot([3 - k, 3 - k, 3], [-3, -3 + k, -3 + k], color=YAZI, lw=1.3)
nokta(ax, *O, "O", dx=-0.55, dy=0.15)
nokta(ax, *A, "A", dx=-0.6, dy=-0.45); nokta(ax, *B, "B", dx=0.2, dy=-0.45)
nokta(ax, *C, "C", dx=0.2, dy=0.2); nokta(ax, *D, "D", dx=0.2, dy=-0.5)
nokta(ax, *K, "K", dx=-0.2, dy=-0.65, renk=KIRMIZI); nokta(ax, *L, "L", dx=0.2, dy=0.1, renk=KIRMIZI)
ax.set_xlim(-5.4, 5.6); ax.set_ylim(-5.4, 5.4)
kaydet(fig, __file__)
