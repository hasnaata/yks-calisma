import sys; sys.path.insert(0, "tools")
from cizim import *

# K: 0 -> 20 m/s, L: 10 -> 20 m/s, 0-10 s.
fig, ax = sekil(4.8, 3.4)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 10], [0, 20], color=MAVI); ax.plot([0, 10], [10, 20], color=KIRMIZI)
ax.text(5.6, 9.2, "K", color=MAVI, fontsize=13, ha="left", va="top")
ax.text(4.4, 16.2, "L", color=KIRMIZI, fontsize=13, ha="right", va="bottom")
ax.plot([10, 10], [0, 20], color=CIZGI, lw=1, ls="--"); ax.plot([0, 10], [20, 20], color=CIZGI, lw=1, ls="--")
ax.set_xlim(0, 12); ax.set_ylim(0, 24)
ax.set_xticks([0, 10]); ax.set_yticks([0, 10, 20]); ax.tick_params(labelsize=12)
ax.set_xlabel("Zaman (s)", fontsize=12); ax.set_ylabel("Hız (m/s)", fontsize=12)
kaydet(fig, __file__)
