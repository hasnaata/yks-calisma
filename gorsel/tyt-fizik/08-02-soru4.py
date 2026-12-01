import sys; sys.path.insert(0, "tools")
from cizim import *

# Basamaklı kap: geniş alt bölüm (yükseklik 2h), dar boyun; su yüzeyi tabandan 4h yukarıda.
# K ve L tabandan h yükseklikte (derinlik 3h), M boyunda tabandan 3h yükseklikte (derinlik h).
fig, ax = sekil(5.0, 3.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([(0, 0), (6, 0), (6, 2), (2, 2), (2, 4), (0, 4)], facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot([0, 0, 6, 6, 2, 2], [4.8, 0, 0, 2, 2, 4.8], color=YAZI, lw=2.2)
ax.plot([0, 2], [4, 4], color=MAVI, lw=1.6)
for y in (1, 2, 3, 4):
    ax.plot([-0.9, 0], [y, y], ls=":", color=SOLUK, lw=1)
for y in (0.5, 1.5, 2.5, 3.5):
    ax.text(-0.6, y, "h", ha="center", va="center", fontsize=12)
ax.plot([-0.9, 0], [0, 0], ls=":", color=SOLUK, lw=1)
for ad, x, y in (("K", 1.0, 1.0), ("L", 4.6, 1.0), ("M", 1.0, 3.0)):
    ax.plot(x, y, "o", color=KIRMIZI, markersize=7, zorder=5)
    ax.text(x + 0.18, y + 0.12, ad, color=KIRMIZI, fontsize=13, fontweight="bold")
ax.text(4.0, -0.3, "su", ha="center", va="top", fontsize=12, color=MAVI)
ax.set_xlim(-1.2, 6.3); ax.set_ylim(-0.8, 5.0)
kaydet(fig, __file__)
