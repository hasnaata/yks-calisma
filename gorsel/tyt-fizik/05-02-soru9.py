import sys; sys.path.insert(0, "tools")
from cizim import *

# Su 200 g: 20 -> 40 °C (4 dk); yağ 160 g: 20 -> 70 °C (4 dk). Özdeş ısıtıcılar.
fig, ax = sekil(5.2, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 4.9); ax.set_ylim(0, 80)
ax.set_xticks(range(0, 5)); ax.set_yticks(range(0, 81, 10))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Zaman (dk)"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot([0, 4], [20, 70], color=SARI); ax.text(4.1, 70, "Yağ", color=SARI, fontsize=13, fontweight="bold", va="center")
ax.plot([0, 4], [20, 40], color=MAVI); ax.text(4.1, 40, "Su", color=MAVI, fontsize=13, fontweight="bold", va="center")
kaydet(fig, __file__)
