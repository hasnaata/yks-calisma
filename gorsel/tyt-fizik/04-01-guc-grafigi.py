import sys; sys.path.insert(0, "tools")
from cizim import *

# K: 400 J / 10 s = 40 W, L: 400 J / 20 s = 20 W.
fig, ax = sekil(6, 3.9)
ax.set_xlim(0, 25); ax.set_ylim(0, 560)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 12.5], [0, 500], color=MAVI, lw=2.6); ax.text(12.9, 500, "K", color=MAVI, fontsize=14, va="center", weight="bold")
ax.plot([0, 25], [0, 500], color=SARI, lw=2.6); ax.text(22.3, 370, "L", color=SARI, fontsize=14, va="center", weight="bold")
ax.plot([0, 20], [400, 400], ":", color=SOLUK, lw=1.3)
ax.plot([10, 10], [0, 400], ":", color=SOLUK, lw=1.3); ax.plot([20, 20], [0, 400], ":", color=SOLUK, lw=1.3)
ax.set_xticks([0, 5, 10, 15, 20, 25]); ax.set_yticks([0, 100, 200, 300, 400, 500])
ax.set_xlabel("Zaman t (s)"); ax.set_ylabel("Yapılan iş W (J)")
kaydet(fig, __file__)
