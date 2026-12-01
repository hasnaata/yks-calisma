import sys; sys.path.insert(0, "tools")
from cizim import *

# Kinetik enerji–hızın karesi grafiği: K (4 kg) ve L (1 kg).
fig, ax = sekil(4.6, 3.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 8], [0, 16], color=MAVI); ax.text(6.4, 15.2, "K", color=MAVI, fontsize=14, weight="bold", ha="right")
ax.plot([0, 16], [0, 8], color=KIRMIZI); ax.text(15.6, 6.6, "L", color=KIRMIZI, fontsize=14, weight="bold")
ax.set_xlim(0, 17); ax.set_ylim(0, 17)
ax.set_xticks([0, 4, 8, 12, 16]); ax.set_yticks([0, 4, 8, 12, 16])
ax.set_xlabel("v² (m²/s²)"); ax.set_ylabel("Eₖ (J)")
kaydet(fig, __file__)
