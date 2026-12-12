import sys; sys.path.insert(0, "tools")
from cizim import *

# O merkezli çember. A 180°, B 70°, C 0°, D 230°. [AC] çap. m(AB) = 110°, m(CD) = 130°.
fig, ax = sekil(3.8, 3.6)
ax.axis("off"); ax.set_aspect("equal")
r = 1.0
P = lambda d: np.array([r * np.cos(np.radians(d)), r * np.sin(np.radians(d))])
ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.3, 1.3)
ax.add_patch(patches.Circle((0, 0), r, fill=False, color=YAZI, lw=2))
A, B, C, D = P(180), P(70), P(0), P(230)
ax.plot([A[0], C[0]], [A[1], C[1]], color=YAZI, lw=1.6)
ax.plot(0, 0, "o", color=YAZI, ms=4); ax.text(-0.05, 0.08, "O", fontsize=12)
for p, t, dx, dy in [(A, "A", -0.22, -0.05), (B, "B", 0.03, 0.06), (C, "C", 0.06, -0.05), (D, "D", -0.2, -0.2)]:
    ax.plot(*p, "o", color=YAZI, ms=5, zorder=5); ax.text(p[0] + dx, p[1] + dy, t, fontsize=13)
kaydet(fig, __file__)
