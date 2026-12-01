import sys; sys.path.insert(0, "tools")
from cizim import *

# X: 20 cm³ -> 40 g, Y: 40 cm³ -> 20 g
fig, ax = sekil(4.8, 3.9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 52); ax.set_ylim(0, 52)
ax.set_xticks(range(0, 51, 10)); ax.set_yticks(range(0, 51, 10))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Hacim (cm³)"); ax.set_ylabel("Kütle (g)")
ax.plot([0, 25], [0, 50], color=MAVI); ax.text(23, 48, "X", color=MAVI, fontsize=14, fontweight="bold", ha="right")
ax.plot([0, 50], [0, 25], color=YESIL); ax.text(50, 19, "Y", color=YESIL, fontsize=14, fontweight="bold", ha="right")
kaydet(fig, __file__)
