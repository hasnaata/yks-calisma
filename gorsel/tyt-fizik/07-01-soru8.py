import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5.2, 4.0)
ax.set_xlim(0, 8.6); ax.set_ylim(0, 16.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks(range(0, 9, 1)); ax.set_yticks(range(0, 17, 3))
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 5], [0, 15], color=KIRMIZI); ax.text(5.1, 15, "X", color=KIRMIZI, fontsize=14, fontweight="bold", va="center")
ax.plot([0, 8], [0, 8], color=MAVI); ax.text(8.1, 8, "Y", color=MAVI, fontsize=14, fontweight="bold", va="center")
ax.set_xlabel("Zaman (s)"); ax.set_ylabel("Kesitten geçen yük (C)")
kaydet(fig, __file__)
