import sys; sys.path.insert(0, "tools")
from cizim import *

# K: 0 -> 60 m, L: 30 -> 60 m, 0-6 s.
fig, ax = sekil(4.6, 3.4)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 6], [0, 60], color=MAVI); ax.plot([0, 6], [30, 60], color=KIRMIZI)
ax.text(3.3, 26, "K", color=MAVI, fontsize=13, fontweight="bold")
ax.text(2.6, 48, "L", color=KIRMIZI, fontsize=13, fontweight="bold")
ax.plot([6, 6], [0, 60], color=CIZGI, lw=1, ls="--"); ax.plot([0, 6], [60, 60], color=CIZGI, lw=1, ls="--")
ax.set_xlim(0, 7); ax.set_ylim(0, 68)
ax.set_xticks([0, 6]); ax.set_yticks([0, 30, 60]); ax.tick_params(labelsize=12)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("Konum (m)", fontsize=12)
kaydet(fig, __file__)
