import sys; sys.path.insert(0, "tools")
from cizim import *

# Erlende HCl çözeltisi ve Mg şerit; ağza takılı balon şişiyor.
fig, ax = sekil(4.2, 4.4)
ax.set_aspect("equal"); ax.axis("off")
# erlen gövdesi
xs = [0.0, 2.6, 1.6, 1.6, 1.0, 1.0, 0.0]
ys = [0.0, 0.0, 2.0, 2.6, 2.6, 2.0, 0.0]
xs = [x - 0.0 for x in xs]
govde = [(0.0, 0.0), (2.6, 0.0), (1.6, 2.0), (1.6, 2.6), (1.0, 2.6), (1.0, 2.0)]
sivi = [(0.0, 0.0), (2.6, 0.0), (2.05, 1.1), (0.55, 1.1)]
ax.add_patch(patches.Polygon(sivi, closed=True, fc=MAVI_ACIK, ec="none", zorder=1))
ax.add_patch(patches.Polygon(govde, closed=True, fc="none", ec=SOLUK, lw=2, zorder=3))
# Mg şerit
ax.add_patch(patches.Rectangle((0.9, 0.08), 0.8, 0.1, fc="#9aa0a8", ec=SOLUK, lw=1, zorder=4))
for (x, y) in [(1.0, 0.4), (1.3, 0.55), (1.55, 0.35), (1.2, 0.8), (1.45, 0.95)]:
    ax.add_patch(patches.Circle((x, y), 0.05, fc="white", ec=SOLUK, lw=0.8, zorder=4))
# balon
ax.add_patch(patches.Ellipse((1.3, 3.45), 1.3, 1.5, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.6, zorder=3))
ax.add_patch(patches.Rectangle((1.0, 2.5), 0.6, 0.3, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.4, zorder=4))
ax.text(2.25, 3.6, "balon", ha="left", va="center", fontsize=12)
ax.text(2.6, 0.75, "HCl(suda)\n(yeterince)", ha="left", va="center", fontsize=12)
ax.annotate("2,4 g Mg şerit", xy=(1.3, 0.13), xytext=(0.2, -0.55), fontsize=12, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=1))
ax.set_xlim(-0.3, 4.2); ax.set_ylim(-0.8, 4.3)
kaydet(fig, __file__)
