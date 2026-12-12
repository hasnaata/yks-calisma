import sys; sys.path.insert(0, "tools")
from cizim import *

# y = arcsin(3/5) ise sin y = 3/5: karşı kenar 3, hipotenüs 5, komşu kenar 4.
fig, ax = sekil(4.6, 3.4)
ax.axis("off"); ax.set_aspect("equal")
A, B, C = (0, 0), (4, 0), (4, 3)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Rectangle((3.65, 0), 0.35, 0.35, fill=False, edgecolor=MAVI, lw=1.4))
aci(ax, A, B, C, r=0.9, ad="y", renk=KIRMIZI)
ax.text(2, -0.3, "4", ha="center", va="top", fontsize=14, color=YESIL, fontweight="bold")
ax.text(4.2, 1.5, "3", ha="left", va="center", fontsize=14)
ax.text(1.75, 1.75, "5", ha="right", va="bottom", fontsize=14)
ax.set_xlim(-0.4, 5.0); ax.set_ylim(-0.8, 3.4)
kaydet(fig, __file__)
