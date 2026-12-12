import sys; sys.path.insert(0, "tools")
from cizim import *

# x = 4 için |AH| = |HB| = 7. Ölçekli çizim: r = √(49 + 16) ≈ 8,06, |OH| = 4 (OH değeri soruda verilmiyor).
r = np.sqrt(49 + 16); O = np.array([0.0, 0.0]); A = np.array([-7.0, -4.0]); B = np.array([7.0, -4.0]); H = (A + B) / 2
print("r", r)
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, B), color=YAZI)
ax.plot(*zip(O, H), color=KIRMIZI)
k = 0.6
ax.plot([k, k, 0], [-4, -4 + k, -4 + k], color=YAZI, lw=1.3)
nokta(ax, *O, "O", dx=-0.9, dy=0.2)
nokta(ax, *A, "A", dx=-1.0, dy=-0.8); nokta(ax, *B, "B", dx=0.35, dy=-0.8); nokta(ax, *H, "H", dx=-0.35, dy=-1.1)
ax.text(-3.5, -3.6, "x + 3", fontsize=14, ha="center", va="bottom")
ax.text(3.5, -3.6, "2x − 1", fontsize=14, ha="center", va="bottom")
ax.set_xlim(-8.7, 8.7); ax.set_ylim(-8.7, 8.7)
kaydet(fig, __file__)
