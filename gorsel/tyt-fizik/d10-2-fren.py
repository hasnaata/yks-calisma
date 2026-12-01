import sys; sys.path.insert(0, "tools")
from cizim import *

# Kuru asfaltta kayarak frenleme: 20 m/s'den 2,5 s'de durma.
fig, ax = sekil(4.6, 3.3)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 2.5], [20, 0], color=MAVI)
ax.set_xlim(0, 3.5); ax.set_ylim(0, 24)
ax.set_xticks([0.5, 1, 1.5, 2, 2.5, 3]); ax.set_xticklabels(["0,5", "1", "1,5", "2", "2,5", "3"])
ax.set_yticks([5, 10, 15, 20]); ax.tick_params(labelsize=11)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("Hız (m/s)", fontsize=12)
kaydet(fig, __file__)
