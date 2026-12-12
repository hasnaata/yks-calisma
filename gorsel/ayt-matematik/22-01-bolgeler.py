import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.2, 4.6)
eksenler(ax, x=(-5, 5), y=(-4.4, 4.4), izgara=False)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
ax.add_patch(patches.Rectangle((0, 0), 5, 4.4, color=MAVI_ACIK, zorder=0))
ax.add_patch(patches.Rectangle((-5, 0), 5, 4.4, color=YESIL_ACIK, zorder=0))
ax.add_patch(patches.Rectangle((-5, -4.4), 5, 4.4, color=SARI_ACIK, zorder=0))
ax.add_patch(patches.Rectangle((0, -4.4), 5, 4.4, color=KIRMIZI_ACIK, zorder=0))
for (x, y, ad, isaret, r) in [(2.5, 2.6, "I. bölge", "x > 0, y > 0", MAVI), (-2.5, 2.6, "II. bölge", "x < 0, y > 0", YESIL),
                              (-2.5, -1.8, "III. bölge", "x < 0, y < 0", SARI), (2.5, -1.8, "IV. bölge", "x > 0, y < 0", KIRMIZI)]:
    ax.text(x, y, ad, ha="center", fontsize=14, color=r, fontweight="bold")
    ax.text(x, y - 0.8, isaret, ha="center", fontsize=12, color=YAZI)
ax.text(0.2, -0.45, "O", fontsize=13)
kaydet(fig, __file__)
