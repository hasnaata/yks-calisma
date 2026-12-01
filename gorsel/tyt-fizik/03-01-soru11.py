import sys; sys.path.insert(0, "tools")
from cizim import *

# Hız-zaman: 0-20 s +6 m/s, 20-30 s -3 m/s.
fig, ax = sekil(4.8, 3.4)
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
ax.axhline(0, color=SOLUK, lw=1)
ax.plot([0, 20], [6, 6], color=MAVI); ax.plot([20, 30], [-3, -3], color=MAVI)
ax.plot([20, 20], [-3, 6], color=CIZGI, lw=1, ls="--"); ax.plot([30, 30], [-3, 0], color=CIZGI, lw=1, ls="--")
ax.set_xlim(0, 35); ax.set_ylim(-4.5, 8)
ax.set_xticks([]); ax.set_yticks([-3, 0, 6], ["−3", "0", "6"]); ax.tick_params(labelsize=12)
for t in (10, 20, 30):
    ax.plot([t, t], [-0.25, 0.25], color=SOLUK, lw=1)
ax.text(10, -0.5, "10", ha="center", va="top", fontsize=12, color=SOLUK)
ax.text(20.6, 0.4, "20", ha="left", va="bottom", fontsize=12, color=SOLUK)
ax.text(30.6, 0.4, "30", ha="left", va="bottom", fontsize=12, color=SOLUK)
ax.text(35, 1.6, "Zaman (s)", ha="right", va="bottom", fontsize=12)
ax.set_ylabel("Hız (m/s)", fontsize=12)
kaydet(fig, __file__)
