import sys; sys.path.insert(0, "tools")
from cizim import *

# İvme-zaman: 0-3 s: -2; 3-5 s: 0; 5-9 s: -3 (m/s²).
fig, ax = sekil(5.0, 3.4)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position("zero")
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 3], [-2, -2], color=MAVI); ax.plot([3, 5], [0, 0], color=MAVI, lw=3.2); ax.plot([5, 9], [-3, -3], color=MAVI)
ax.set_xlim(0, 11.2); ax.set_ylim(-4, 1.5)
ax.set_xticks([1, 2, 3, 4, 5, 6, 7, 8, 9]); ax.set_yticks([-3, -2, -1]); ax.set_yticklabels(["−3", "−2", "−1"])
ax.tick_params(labelsize=11)
ax.text(11.2, 0.25, "Zaman (s)", ha="right", fontsize=12)
ax.set_ylabel("İvme (m/s²)", fontsize=12)
kaydet(fig, __file__)
