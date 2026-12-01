import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: yatay borunun K, L, M noktalarında ölçülen su sürati (m/s): 2, 6, 3.
fig, ax = sekil(4.4, 3.0)
ad = ["K", "L", "M"]; v = [2, 6, 3]
ax.bar(ad, v, width=0.5, color=MAVI_ACIK, edgecolor=MAVI, lw=1.6)
ax.set_ylim(0, 7); ax.set_yticks(range(0, 8))
ax.set_ylabel("Sürat (m/s)"); ax.set_xlabel("Nokta")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
