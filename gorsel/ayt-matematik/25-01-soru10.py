import sys; sys.path.insert(0, "tools")
from cizim import *

# O merkezli çember, d doğrusu A'da teğet. [OB yarıçapının uzantısı d'yi C'de keser. m(AOB) = 50°.
fig, ax = sekil(4.8, 3.6)
ax.axis("off"); ax.set_aspect("equal")
r = 1.0
O = np.array([0.0, 0.0]); A = np.array([0.0, -r])
B = np.array([r * np.sin(np.radians(50)), -r * np.cos(np.radians(50))])
C = np.array([r * np.tan(np.radians(50)), -r])
ax.set_xlim(-1.3, 2.0); ax.set_ylim(-1.45, 1.15)
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.annotate("", xy=(1.95, -r), xytext=(-1.25, -r), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.6))
ax.text(-1.2, -r + 0.08, "d", color=MAVI, fontsize=13)
ax.plot([0, 0], [0, -r], color=YAZI, lw=1.6)
ax.plot([0, C[0]], [0, C[1]], color=YAZI, lw=1.6)
for p, t, dx, dy in [(O, "O", -0.2, 0.05), (A, "A", -0.12, -0.3), (B, "B", 0.06, 0.06), (C, "C", 0.0, -0.3)]:
    ax.plot(*p, "o", color=YAZI, ms=5, zorder=5); ax.text(p[0] + dx, p[1] + dy, t, fontsize=13)
aci(ax, (0, 0), (0, -1), (B[0], B[1]), r=0.3, ad="50°", renk=KIRMIZI)
aci(ax, tuple(C), (0, 0), (0, -1), r=0.3, ad="x", renk=YESIL)
kaydet(fig, __file__)
