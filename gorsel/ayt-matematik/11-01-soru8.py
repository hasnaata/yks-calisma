import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC dik üçgen (B dik), |AB| = 8, |BD| = 6, |BC| = 15; D, BC üzerinde. Ölçekli.
fig, ax = sekil(6.0, 3.8)
ax.axis("off"); ax.set_aspect("equal")
A, B, D, C = (0, 8), (0, 0), (6, 0), (15, 0)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.plot([A[0], D[0]], [A[1], D[1]], color=MAVI, lw=2)
ax.add_patch(patches.Rectangle((0, 0), 0.7, 0.7, fill=False, edgecolor=MAVI, lw=1.3))
aci(ax, A, D, C, r=2.2, ad="x", renk=KIRMIZI)
for p, ad, dx, dy in ((A, "A", -0.5, 0.2), (B, "B", -0.5, -0.4), (D, "D", 0, -0.8), (C, "C", 0.5, -0.4)):
    ax.text(p[0] + dx, p[1] + dy, ad, ha="center", va="center", fontsize=14, fontweight="bold")
ax.text(-0.5, 4, "8", ha="right", va="center", fontsize=13)
ax.text(3, -0.8, "6", ha="center", va="center", fontsize=13)
ax.text(10.5, -0.8, "9", ha="center", va="center", fontsize=13)
ax.set_xlim(-1.8, 16.2); ax.set_ylim(-1.6, 9.2)
kaydet(fig, __file__)
