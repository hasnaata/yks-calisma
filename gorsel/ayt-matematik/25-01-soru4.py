import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 6, |OP| = 10, |PT| = 8 sorulan (ölçek 0,15). T teğet noktası.
k = 0.15
fig, ax = sekil(4.8, 3.2)
ax.axis("off"); ax.set_aspect("equal")
r = 6 * k
O = np.array([0.0, 0.0]); T = np.array([0.0, r]); P = np.array([8 * k, r])
ax.set_xlim(-1.2, 2.0); ax.set_ylim(-1.05, 1.3)
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.annotate("", xy=(1.95, r), xytext=(-1.1, r), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.6))
ax.plot([0, P[0]], [0, P[1]], color=SOLUK, lw=1.5)
for p, t, dx, dy in [(O, "O", -0.17, -0.17), (T, "T", -0.17, 0.1), (P, "P", 0.02, 0.1)]:
    ax.plot(*p, "o", color=YAZI, ms=5, zorder=5); ax.text(p[0] + dx, p[1] + dy, t, fontsize=13)
ax.text(0.5, r + 0.1, "?", color=MAVI, fontsize=13)
ax.text(P[0] / 2 - 0.22, P[1] / 2 + 0.02, "10", color=SOLUK, fontsize=12)
kaydet(fig, __file__)
