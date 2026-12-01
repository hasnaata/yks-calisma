import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.2, 4.0)
ax.set_xlim(0, 4.6); ax.set_ylim(0, 13.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks(range(0, 5)); ax.set_yticks(range(0, 14, 2))
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 4], [0, 12], color=KIRMIZI); ax.text(4.08, 12, "X", color=KIRMIZI, fontsize=14, fontweight="bold", va="center")
ax.plot([0, 4], [0, 4], color=MAVI); ax.text(4.08, 4, "Y", color=MAVI, fontsize=14, fontweight="bold", va="center")
ax.set_xlabel("Telin boyu (m)"); ax.set_ylabel("Direnç (Ω)")
kaydet(fig, __file__)
