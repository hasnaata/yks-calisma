import sys; sys.path.insert(0, "tools")
from cizim import *

# K: c = 0,6 cal/g·°C ; L: c = 0,2 cal/g·°C
fig, ax = sekil(5.2, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 230); ax.set_ylim(0, 132)
ax.set_xticks(range(0, 201, 50)); ax.set_yticks(range(0, 121, 20))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Kütle (g)"); ax.set_ylabel("Isı sığası (cal/°C)")
ax.plot([0, 200], [0, 120], color=KIRMIZI); ax.text(205, 120, "K", color=KIRMIZI, fontsize=14, fontweight="bold", va="center")
ax.plot([0, 200], [0, 40], color=MAVI); ax.text(205, 40, "L", color=MAVI, fontsize=14, fontweight="bold", va="center")
kaydet(fig, __file__)
