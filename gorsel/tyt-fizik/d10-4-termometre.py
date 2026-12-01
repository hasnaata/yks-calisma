import sys; sys.path.insert(0, "tools")
from cizim import *

# Y termometresi - Celsius: (20, 40) ile (60, 100) arası ölçümler.
fig, ax = sekil(4.8, 3.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.plot([20, 60], [40, 100], color=MAVI)
ax.plot([20, 60], [40, 100], "o", color=MAVI, markersize=6)
ax.plot([20, 20], [0, 40], color=SOLUK, ls="--", lw=1); ax.plot([0, 20], [40, 40], color=SOLUK, ls="--", lw=1)
ax.plot([60, 60], [0, 100], color=SOLUK, ls="--", lw=1); ax.plot([0, 60], [100, 100], color=SOLUK, ls="--", lw=1)
ax.set_xlim(0, 80); ax.set_ylim(0, 120)
ax.set_xticks([20, 40, 60, 80]); ax.set_yticks([20, 40, 60, 80, 100, 120]); ax.tick_params(labelsize=12)
ax.set_xlabel("Celsius termometresi (°C)", fontsize=12); ax.set_ylabel("Y termometresi (°Y)", fontsize=12)
kaydet(fig, __file__)
