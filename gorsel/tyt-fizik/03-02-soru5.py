import sys; sys.path.insert(0, "tools")
from cizim import *

# İvme-zaman: 0-5 s arasında 2 m/s^2.
fig, ax = sekil(4.6, 3.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 5], [2, 2], color=MAVI)
ax.plot([5, 5], [0, 2], color=CIZGI, lw=1, ls="--")
ax.set_xlim(0, 6.5); ax.set_ylim(0, 3)
ax.set_xticks([0, 5]); ax.set_yticks([0, 2]); ax.tick_params(labelsize=12)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("İvme (m/s²)", fontsize=12)
kaydet(fig, __file__)
