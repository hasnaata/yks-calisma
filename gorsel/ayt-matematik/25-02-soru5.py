import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 17, |AB| = 16, |OH| = 15, |HC| = 2. C, AB'nin orta dikmesi üzerinde, küçük yayda.
O = np.array([0.0, 0.0]); A = np.array([-8.0, -15.0]); B = np.array([8.0, -15.0]); H = np.array([0.0, -15.0]); C = np.array([0.0, -17.0])
fig, ax = sekil(4.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 17, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, B), color=YAZI)
ax.plot(*zip(O, C), color=KIRMIZI, ls="--", lw=1.6)
k = 1.0
ax.plot([k, k, 0], [-15, -15 + k, -15 + k], color=YAZI, lw=1.3)
nokta(ax, *O, "O", dx=-2.0, dy=0.3)
nokta(ax, *A, "A", dx=-2.4, dy=-1.4); nokta(ax, *B, "B", dx=1.0, dy=-1.4); nokta(ax, *H, "H", dx=-2.4, dy=0.7); nokta(ax, *C, "C", dx=-0.6, dy=-2.6)
ax.annotate("|HC| = 2", xy=(0.4, -16.0), xytext=(4.2, -18.9), fontsize=13, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1.0))
ax.set_xlim(-18.5, 18.5); ax.set_ylim(-20.0, 18.5)
kaydet(fig, __file__)
