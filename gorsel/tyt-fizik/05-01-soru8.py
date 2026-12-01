import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma Soru 8: X termometresi ile Celsius termometresinin gösterdiği değerler.
fig, ax = sekil(5.2, 4.0)
eksenler(ax, x=(-4, 56), y=(-6, 95), izgara=False)
ax.texts[-2].set_text(""); ax.texts[-1].set_text("")
ax.plot([0, 50], [10, 85], color=MAVI, lw=2.4)
ax.plot(0, 10, "o", color=MAVI, markersize=7, zorder=5)
ax.plot(40, 70, "o", color=MAVI, markersize=7, zorder=5)
ax.plot([40, 40], [0, 70], ls="--", color=SOLUK, lw=1.2)
ax.plot([0, 40], [70, 70], ls="--", color=SOLUK, lw=1.2)
ax.set_xticks([40]); ax.set_yticks([10, 70])
ax.tick_params(labelsize=12)
ax.text(55, 3, "C (°C)", ha="right", va="bottom", fontsize=12)
ax.text(1.5, 94, "X (°X)", ha="left", va="top", fontsize=12)
kaydet(fig, __file__)
