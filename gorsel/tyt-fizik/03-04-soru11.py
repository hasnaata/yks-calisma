import sys; sys.path.insert(0, "tools")
from cizim import *

# Net kuvvet-zaman: 0-2 s 6 N, 2-4 s 0.
fig, ax = sekil(4.6, 3.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 2], [6, 6], color=MAVI); ax.plot([2, 4], [0, 0], color=MAVI, lw=3.2)
ax.plot([2, 2], [0, 6], color=CIZGI, lw=1, ls="--", zorder=0)
ax.set_xlim(0, 4.8); ax.set_ylim(0, 7.5)
ax.set_xticks([0, 2, 4]); ax.set_yticks([0, 6]); ax.tick_params(labelsize=12)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("Net kuvvet (N)", fontsize=12)
kaydet(fig, __file__)
