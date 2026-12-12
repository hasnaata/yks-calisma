import sys; sys.path.insert(0, "tools")
from cizim import *

# Kaynaktaki ispat: A açısı α + β, AH yüksekliği h; BH = x, HC = y, AB = c, AC = b.
fig, ax = sekil(5.2, 3.9)
ax.axis("off"); ax.set_aspect("equal")
A, B, C, H = (0, 3.2), (-2.2, 0), (3.0, 0), (0, 0)
ax.add_patch(patches.Polygon([A, B, H], closed=True, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2))
ax.add_patch(patches.Polygon([A, H, C], closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Rectangle((0, 0), 0.25, 0.25, fill=False, edgecolor=YAZI, lw=1.2))
aci(ax, A, B, H, r=0.75, ad="α", renk=YESIL)
aci(ax, A, H, C, r=0.75, ad="β", renk=MAVI)
for p, ad, dx, dy in ((A, "A", 0, 0.15), (B, "B", -0.2, -0.1), (C, "C", 0.2, -0.1), (H, "H", 0, -0.3)):
    ax.text(p[0] + dx, p[1] + dy, ad, ha="center", va="center", fontsize=14, fontweight="bold")
ax.text(-1.1, -0.3, "x", ha="center", fontsize=14); ax.text(1.5, -0.3, "y", ha="center", fontsize=14)
ax.text(0.12, 1.3, "h", fontsize=14)
ax.text(-1.35, 1.75, "c", fontsize=14, color=YESIL); ax.text(1.65, 1.75, "b", fontsize=14, color=MAVI)
ax.set_xlim(-2.7, 3.5); ax.set_ylim(-0.6, 3.6)
kaydet(fig, __file__)
