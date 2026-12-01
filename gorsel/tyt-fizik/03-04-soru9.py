import sys; sys.path.insert(0, "tools")
from cizim import *

# Hız-zaman: 0-4 s 0->8, 4-8 s 8, 8-10 s 8->0.
fig, ax = sekil(4.8, 3.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 4, 8, 10], [0, 8, 8, 0], color=MAVI)
for x in (4, 8): ax.plot([x, x], [0, 8], color=CIZGI, lw=1, ls="--", zorder=0)
ax.set_xlim(0, 11.2); ax.set_ylim(0, 10)
ax.set_xticks([0, 4, 8, 10]); ax.set_yticks([0, 8]); ax.tick_params(labelsize=12)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("Hız (m/s)", fontsize=12)
kaydet(fig, __file__)
