import sys; sys.path.insert(0, "tools")
from cizim import *

# Hız-zaman: (0,0)-(4,12)-(8,12)-(10,0).
fig, ax = sekil(4.8, 3.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 4, 8, 10], [0, 12, 12, 0], color=MAVI)
for t in (4, 8): ax.plot([t, t], [0, 12], color=CIZGI, lw=1, ls="--")
ax.plot([0, 4], [12, 12], color=CIZGI, lw=1, ls="--")
ax.set_xlim(0, 11.5); ax.set_ylim(0, 15)
ax.set_xticks([0, 4, 8, 10]); ax.set_yticks([0, 12]); ax.tick_params(labelsize=12)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("Hız (m/s)", fontsize=12)
kaydet(fig, __file__)
