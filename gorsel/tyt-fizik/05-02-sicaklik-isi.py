import sys; sys.path.insert(0, "tools")
from cizim import *

# K ve L: 20'şer g, 20 °C'den başlıyor. 400 cal ile K 60 °C'ye, L 40 °C'ye çıkıyor.
fig, ax = sekil(5.4, 4.2)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 500); ax.set_ylim(0, 72)
ax.set_xticks(range(0, 401, 100)); ax.set_yticks(range(0, 71, 10))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Verilen ısı (cal)"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot([0, 400], [20, 60], color=KIRMIZI); ax.text(408, 61, "K", color=KIRMIZI, fontsize=14, fontweight="bold")
ax.plot([0, 400], [20, 40], color=MAVI); ax.text(408, 39, "L", color=MAVI, fontsize=14, fontweight="bold")
ax.plot([400, 400], [0, 60], ":", color=SOLUK, lw=1.3)
for y, r in ((60, KIRMIZI), (40, MAVI)):
    ax.plot(400, y, "o", color=r, markersize=6)
ax.annotate("", xy=(440, 60), xytext=(440, 20), arrowprops=dict(arrowstyle="<->", color=KIRMIZI, lw=1.4))
ax.text(448, 30, "40 °C", color=KIRMIZI, fontsize=11, rotation=90, va="center")
ax.annotate("", xy=(465, 40), xytext=(465, 20), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.plot([400, 470], [20, 20], ":", color=SOLUK, lw=1.0)
ax.text(472, 30, "20 °C", color=MAVI, fontsize=11, rotation=90, va="center")
kaydet(fig, __file__)
