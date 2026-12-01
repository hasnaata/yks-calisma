import sys; sys.path.insert(0, "tools")
from cizim import *

# X: 30 -> 50 °C, Y: 0 -> 40 °C; ikisi de 4Q ısı alıyor.
fig, ax = sekil(5.2, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 4.7); ax.set_ylim(0, 60)
ax.set_xticks(range(0, 5)); ax.set_xticklabels(["0", "Q", "2Q", "3Q", "4Q"]); ax.set_yticks(range(0, 61, 10))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Verilen ısı"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot([0, 4], [30, 50], color=KIRMIZI); ax.text(4.1, 50, "X", color=KIRMIZI, fontsize=14, fontweight="bold", va="center")
ax.plot([0, 4], [0, 40], color=MAVI); ax.text(4.1, 40, "Y", color=MAVI, fontsize=14, fontweight="bold", va="center")
kaydet(fig, __file__)
