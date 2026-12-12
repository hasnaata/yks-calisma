import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC dik üçgeni (B dik), AB = 3, BC = 4; D noktası BC'nin C tarafındaki uzantısında. ACD dış açısı x.
fig, ax = sekil(5.8, 3.6)
ax.axis("off"); ax.set_aspect("equal")
A, B, C, D = (0, 3), (0, 0), (4, 0), (6.2, 0)
ax.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], color=MAVI, lw=2.2)
ax.plot([C[0], D[0]], [0, 0], color=MAVI, lw=2.2)
for (p, ad, dx, dy) in ((A, "A", -0.3, 0.05), (B, "B", -0.3, -0.35), (C, "C", -0.1, -0.42), (D, "D", 0.05, -0.42)):
    nokta(ax, p[0], p[1], renk=YAZI); ax.text(p[0] + dx, p[1] + dy, ad, fontsize=13)
ax.plot([0, 0.3, 0.3], [0.3, 0.3, 0], color=YAZI, lw=1.2)
ax.text(-0.45, 1.5, "3", fontsize=13, ha="center", va="center")
ax.text(2, -0.3, "4", fontsize=13, ha="center", va="top")
ax.text(2.2, 1.75, "5", fontsize=13, ha="center", va="center")
aci(ax, C, D, A, r=0.55, ad="x", renk=KIRMIZI)
ax.set_xlim(-0.8, 6.7); ax.set_ylim(-0.75, 3.4)
kaydet(fig, __file__)
