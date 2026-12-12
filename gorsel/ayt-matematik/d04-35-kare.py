import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 35: ABCD karesi, kenar 6. A ve C merkezli, 6 yarıçaplı çeyrek çember yayları; aradaki bölge boyalı.
a = 6.0
A, B, C, D = np.array([0, 0.0]), np.array([a, 0.0]), np.array([a, a]), np.array([0.0, a])
th = np.linspace(0, np.pi / 2, 200)
yay1 = np.c_[a * np.cos(th), a * np.sin(th)]                 # A merkezli: B'den D'ye
yay2 = np.c_[a - a * np.cos(th), a - a * np.sin(th)]         # C merkezli: D'den B'ye
fig, ax = sekil(4.2, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.fill(np.r_[yay1[:, 0], yay2[:, 0]], np.r_[yay1[:, 1], yay2[:, 1]], color=MAVI_ACIK, zorder=1)
ax.plot(*yay1.T, color=MAVI, lw=1.8); ax.plot(*yay2.T, color=MAVI, lw=1.8)
ax.plot(*zip(A, B, C, D, A), color=YAZI)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(-0.3, -0.3, "A", ha="right", va="top"); ax.text(a + 0.3, -0.3, "B", ha="left", va="top")
ax.text(a + 0.3, a + 0.3, "C", ha="left", va="bottom"); ax.text(-0.3, a + 0.3, "D", ha="right", va="bottom")
ax.text(a / 2, -0.35, "6", ha="center", va="top")
ax.set_xlim(-1.0, a + 1.0); ax.set_ylim(-1.0, a + 1.0)
kaydet(fig, __file__)
