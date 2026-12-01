import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: iki pilde kalan yük - zaman grafiği
fig, ax = sekil(5.4, 3.8)
ax.plot([0, 6], [3000, 0], color=MAVI); ax.plot([0, 8], [2000, 0], color=KIRMIZI)
ax.text(2.2, 2050, "X", color=MAVI, fontsize=14, fontweight="bold"); ax.text(5.4, 800, "Y", color=KIRMIZI, fontsize=14, fontweight="bold")
ax.set_xlim(0, 9); ax.set_ylim(0, 3400)
ax.set_xticks(range(0, 10)); ax.set_yticks([0, 1000, 2000, 3000])
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Zaman (saat)"); ax.set_ylabel("Pilde kalan yük (mAh)")
kaydet(fig, __file__)
