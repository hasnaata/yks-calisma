import sys; sys.path.insert(0, "tools")
from cizim import *

# K: 600 J / 20 s, L: 600 J / 30 s.
fig, ax = sekil(5.6, 3.8)
ax.set_xlim(0, 36); ax.set_ylim(0, 1000)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([0, 30], [0, 900], color=MAVI, lw=2.6); ax.text(30.6, 900, "K", color=MAVI, fontsize=14, va="center", weight="bold")
ax.plot([0, 33], [0, 660], color=SARI, lw=2.6); ax.text(33.6, 660, "L", color=SARI, fontsize=14, va="center", weight="bold")
ax.set_xticks([0, 10, 20, 30]); ax.set_yticks([0, 300, 600, 900])
ax.set_xlabel("Zaman t (s)"); ax.set_ylabel("Yapılan iş W (J)")
kaydet(fig, __file__)
