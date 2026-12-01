import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: iki ısıtıcının harcadığı enerji – zaman grafiği
fig, ax = sekil(5.0, 3.9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 20], [0, 60], color=KIRMIZI, lw=2.6); ax.plot([0, 30], [0, 30], color=MAVI, lw=2.6)
ax.plot([20, 20], [0, 60], ls="--", color=SOLUK, lw=1.2); ax.plot([0, 20], [60, 60], ls="--", color=SOLUK, lw=1.2)
ax.plot([30, 30], [0, 30], ls="--", color=SOLUK, lw=1.2); ax.plot([0, 30], [30, 30], ls="--", color=SOLUK, lw=1.2)
ax.text(13, 50, "X", color=KIRMIZI, fontsize=14, fontweight="bold", ha="right", va="center")
ax.text(31, 31.5, "Y", color=MAVI, fontsize=14, fontweight="bold", ha="left", va="bottom")
ax.set_xlim(0, 34); ax.set_ylim(0, 68)
ax.set_xticks([0, 10, 20, 30]); ax.set_yticks([0, 15, 30, 45, 60])
ax.set_xlabel("Zaman (s)"); ax.set_ylabel("Enerji (kJ)")
kaydet(fig, __file__)
