import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma soru 8: sabit sıcaklıkta üç ölçüm (P·V = 6). Eğri çizilmez, yalnızca ölçüm noktaları.
fig, ax = sekil(5.2, 4.0)
ax.set_xlim(0, 5); ax.set_ylim(0, 7)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks(range(0, 6)); ax.set_yticks([0, 1, 1.5, 2, 3, 4, 5, 6])
ax.set_yticklabels(["0", "1", "1,5", "2", "3", "4", "5", "6"])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Hacim (L)"); ax.set_ylabel("Basınç (atm)")
for v, p, ad in ((1, 6, "K"), (2, 3, "L"), (4, 1.5, "M")):
    ax.plot(v, p, "o", color=MAVI, markersize=8, zorder=5)
    ax.text(v + 0.15, p + 0.2, ad, fontsize=13, color=MAVI, fontweight="bold")
kaydet(fig, __file__)
