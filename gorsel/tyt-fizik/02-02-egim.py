import sys; sys.path.insert(0, "tools")
from cizim import *

# X: 20 cm³ -> 60 g (d = 3), Y: 40 cm³ -> 40 g (d = 1)
fig, ax = sekil(5.2, 4.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 52); ax.set_ylim(0, 92)
ax.set_xticks(range(0, 51, 10)); ax.set_yticks(range(0, 91, 20))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Hacim (cm³)"); ax.set_ylabel("Kütle (g)")
ax.plot([0, 28], [0, 84], color=MAVI); ax.text(27, 86, "X", color=MAVI, fontsize=14, fontweight="bold", ha="right")
ax.plot([0, 50], [0, 50], color=YESIL); ax.text(50, 44, "Y", color=YESIL, fontsize=14, fontweight="bold", ha="right")
for (x, y, r) in ((20, 60, MAVI), (40, 40, YESIL)):
    ax.plot([x, x], [0, y], ":", color=r, lw=1.4); ax.plot([0, x], [y, y], ":", color=r, lw=1.4)
    ax.plot(x, y, "o", color=r, markersize=6)
kaydet(fig, __file__)
