import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma soru 9: dereceli silindire özdeş bilyeler tek tek atılıyor.
# Su seviyesi: 0 bilyede 30 mL, 4 bilyede 50 mL (bilye başına 5 mL).
n = np.arange(0, 5)
v = 30 + 5 * n
fig, ax = sekil(5.2, 3.6)
ax.set_xlim(0, 5.4); ax.set_ylim(0, 64)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xticks(range(0, 6)); ax.set_yticks(range(0, 61, 10))
ax.plot(n, v, color=MAVI, marker="o", markersize=6, zorder=4)
ax.set_xlabel("Atılan bilye sayısı")
ax.set_ylabel("Su seviyesi (mL)")
kaydet(fig, __file__)
