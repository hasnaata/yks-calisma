import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 5, T teğet noktası, |PT| = 12, |OP| = 13 (ölçek 0,2).
k = 0.2
fig, ax = sekil(5.0, 3.4)
ax.axis("off"); ax.set_aspect("equal")
O = np.array([0.0, 0.0]); r = 5 * k
T = np.array([0.0, -r]); Pn = np.array([12 * k, -r])
ax.set_xlim(-1.4, 3.3); ax.set_ylim(-1.55, 1.3)
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.annotate("", xy=(3.2, -r), xytext=(-1.3, -r), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.6))
ax.plot([0, 0], [0, -r], color=YESIL, lw=2.2)
ax.plot([0, Pn[0]], [0, Pn[1]], "--", color=SOLUK, lw=1.5)
ax.add_patch(patches.Rectangle((0, -r), 0.12, 0.12, fill=False, color=KIRMIZI, lw=1.2))
for p, t, dx, dy in [(O, "O", -0.2, 0.05), (T, "T", -0.2, -0.28), (Pn, "P", 0.0, 0.12)]:
    ax.plot(*p, "o", color=YAZI, ms=5, zorder=5); ax.text(p[0] + dx, p[1] + dy, t, fontsize=13)
ax.text(0.08, -0.55, "5", color=YESIL, fontsize=12)
ax.text(1.2, -1.32, "12", color=MAVI, fontsize=12)
ax.text(1.3, -0.25, "?", color=SOLUK, fontsize=13)
kaydet(fig, __file__)
