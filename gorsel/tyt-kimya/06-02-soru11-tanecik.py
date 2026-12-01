import sys; sys.path.insert(0, "tools")
from cizim import *

# Kapta 3 N2 ve 5 H2 molekülü modeli; her model 0,1 mol molekülü temsil eder
fig, ax = sekil(5.6, 3.6)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.2, 11.2); ax.set_ylim(-0.3, 6.6)
ax.add_patch(patches.Rectangle((0, 0), 6.6, 6.0, fc="none", ec=SOLUK, lw=1.8))
for (x, y) in [(1.4, 4.7), (4.6, 3.3), (2.0, 1.2)]:
    for d in (-0.32, 0.32):
        ax.add_patch(patches.Circle((x + d, y), 0.36, fc=MAVI_ACIK, ec=MAVI, lw=1.5))
for (x, y) in [(4.0, 5.1), (5.5, 1.3), (2.6, 3.0), (1.0, 2.6), (3.7, 0.7)]:
    for d in (-0.18, 0.18):
        ax.add_patch(patches.Circle((x + d, y), 0.2, fc="white", ec=YAZI, lw=1.3))
# açıklama
for d in (-0.32, 0.32):
    ax.add_patch(patches.Circle((7.7 + d, 4.6), 0.36, fc=MAVI_ACIK, ec=MAVI, lw=1.5))
ax.text(8.5, 4.6, ": N$_2$", va="center", fontsize=13)
for d in (-0.18, 0.18):
    ax.add_patch(patches.Circle((7.7 + d, 3.2), 0.2, fc="white", ec=YAZI, lw=1.3))
ax.text(8.5, 3.2, ": H$_2$", va="center", fontsize=13)
ax.text(7.1, 1.6, "Her model\n0,1 mol molekül", fontsize=11.5, va="center", color=SOLUK)
kaydet(fig, __file__)
