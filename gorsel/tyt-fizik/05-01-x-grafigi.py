import sys; sys.path.insert(0, "tools")
from cizim import *

# X termometresi: donmada −10, kaynamada 140. C = 30 °C iken X = 35.
fig, ax = sekil(5.6, 4.2)
eksenler(ax, x=(-8, 118), y=(-25, 160), izgara=False)
ax.texts[-2].set_text(""); ax.texts[-1].set_text("")
ax.plot([0, 100], [-10, 140], color=MAVI, lw=2.4)
for (c, x) in [(0, -10), (100, 140), (30, 35)]:
    ax.plot(c, x, "o", color=MAVI if c != 30 else KIRMIZI, markersize=7, zorder=5)
ax.plot([30, 30], [0, 35], ls="--", color=KIRMIZI, lw=1.3)
ax.plot([0, 30], [35, 35], ls="--", color=KIRMIZI, lw=1.3)
ax.plot([0, 100], [140, 140], ls="--", color=SOLUK, lw=1)
ax.plot([100, 100], [0, 140], ls="--", color=SOLUK, lw=1)
ax.set_xticks([30, 100]); ax.set_yticks([-10, 35, 140])
ax.set_yticklabels(["−10", "35", "140"])
ax.tick_params(labelsize=12)
ax.text(116, 6, "C (°C)", ha="right", va="bottom", fontsize=12)
ax.text(3, 158, "X (°X)", ha="left", va="top", fontsize=12)
kaydet(fig, __file__)
