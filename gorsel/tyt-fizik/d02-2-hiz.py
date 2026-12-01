import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(5.4, 3.8)
ax.plot([0, 6], [8, -4], color=MAVI, lw=2.6, zorder=4)
ax.set_xlim(0, 7); ax.set_ylim(-6, 10)
ax.set_xticks(range(0, 7)); ax.set_yticks([-4, -2, 0, 2, 4, 6, 8])
ax.set_yticklabels(["−4", "−2", "0", "2", "4", "6", "8"])
ax.grid(True, color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position("zero")
ax.set_ylabel("Hız (m/s)"); ax.text(6.95, 0.35, "Zaman (s)", ha="right", va="bottom", fontsize=13)

kaydet(fig, __file__)
