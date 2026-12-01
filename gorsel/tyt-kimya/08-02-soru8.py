import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: HCl ve NaOH çözeltileri karıştırıldıktan sonra kaptaki tanecikler: 3 Na+, 4 Cl-, 1 H+, 3 H2O.
fig, ax = sekil(3.6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
g = 2.6
ax.add_patch(patches.Rectangle((0.05, 0.05), g - 0.1, 2.0, color=MAVI_ACIK, zorder=1))
ax.plot([0, 0, g, g], [2.5, 0, 0, 2.5], color=SOLUK, lw=2.4, zorder=3)
H, CL, NA, SU = "H$^+$", "Cl$^-$", "Na$^+$", "H$_2$O"
t = [(SU, YESIL), (NA, SOLUK), (CL, SOLUK),
     (CL, SOLUK), (SU, YESIL), (H, KIRMIZI),
     (NA, SOLUK), (CL, SOLUK), (SU, YESIL),
     (CL, SOLUK), (NA, SOLUK)]
yer = [(x, y) for y in (1.75, 1.25, 0.75) for x in (0.45, 1.3, 2.15)] + [(0.85, 0.27), (1.75, 0.27)]
for (yazi, r), (x, y) in zip(t, yer):
    ax.text(x, y, yazi, ha="center", va="center", fontsize=11, color="white", zorder=5,
            bbox=dict(boxstyle="round,pad=0.25", fc=r, ec=r))
ax.text(g / 2, -0.25, "Karışım", ha="center", va="top", fontsize=13, fontweight="bold")
ax.set_xlim(-0.15, g + 0.15); ax.set_ylim(-0.75, 2.6)
kaydet(fig, __file__)
