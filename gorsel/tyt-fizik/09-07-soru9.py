import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: odak noktası O, yüzeydeki L noktasının tam altında. K ve M yüzeyde.
fig, ax = sekil(6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-5, -3.8), 10, 3.8, color=SARI_ACIK, zorder=0))
ax.add_patch(patches.Rectangle((-5, 0), 10, 1.0, color=MAVI_ACIK, zorder=0))
ax.plot([-5, 5], [0, 0], color=YAZI, lw=2, zorder=3)
ax.text(-4.9, 0.15, "Yeryüzü", fontsize=12, va="bottom")
O = (0.5, -2.6)
for r in (0.6, 1.1):
    ax.add_patch(patches.Circle(O, r, fill=False, ec=MAVI, lw=1.4, zorder=2))
ax.plot(*O, "*", color=KIRMIZI, markersize=17, zorder=5)
ax.text(O[0] + 0.35, O[1] - 0.35, "O", fontsize=14, fontweight="bold", color=KIRMIZI, zorder=6)
for ad, x in (("K", -3.0), ("L", 0.5), ("M", 3.6)):
    ax.plot(x, 0, "s", color=YESIL, markersize=9, zorder=5)
    ax.text(x, 0.25, ad, fontsize=14, fontweight="bold", ha="center", color=YESIL)
    ax.plot([O[0], x], [O[1], 0], color=SOLUK, lw=1.2, ls=":", zorder=3)
ax.set_xlim(-5, 5); ax.set_ylim(-3.8, 1.0)
kaydet(fig, __file__)
