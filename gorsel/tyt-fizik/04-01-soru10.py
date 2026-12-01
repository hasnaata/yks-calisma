import sys; sys.path.insert(0, "tools")
from cizim import *

# F = +10 N (0–4 m), −5 N (4–6 m).
fig, ax = sekil(5.6, 3.8)
ax.set_xlim(0, 7); ax.set_ylim(-8, 13)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position("zero")
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 4], [10, 10], color=MAVI, lw=2.6); ax.plot([4, 4], [10, -5], ":", color=MAVI, lw=1.4)
ax.plot([4, 6], [-5, -5], color=MAVI, lw=2.6)
ax.set_xticks([2, 4, 6]); ax.set_yticks([-5, 0, 5, 10]); ax.set_yticklabels(["−5", "0", "5", "10"])
ax.text(7.05, 0.6, "x (m)", ha="right", color=YAZI, fontsize=12)
ax.set_ylabel("Kuvvet F (N)")
kaydet(fig, __file__)
