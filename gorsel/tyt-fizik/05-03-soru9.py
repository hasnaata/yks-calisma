import sys; sys.path.insert(0, "tools")
from cizim import *

# Eşit kütleli K ve L katıları, özdeş ısıtıcılar.
# K: 10 °C -> 40 °C (0-2 dk), erime 2-6 dk, sıvı 40 -> 60 °C (6-8 dk)
# L: 10 °C -> 60 °C (0-5 dk), erime 5-7 dk, sıvı 60 -> 80 °C (7-9 dk)
fig, ax = sekil(5.8, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 10); ax.set_ylim(0, 92)
ax.set_xticks(range(0, 10)); ax.set_yticks(range(0, 91, 10))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Zaman (dk)"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot([0, 2, 6, 8], [10, 40, 40, 60], color=KIRMIZI, lw=2.6)
ax.plot([0, 5, 7, 9], [10, 60, 60, 80], color=MAVI, lw=2.6)
ax.text(8.15, 58, "K", color=KIRMIZI, fontsize=14, fontweight="bold", va="center")
ax.text(9.15, 80, "L", color=MAVI, fontsize=14, fontweight="bold", va="center")
kaydet(fig, __file__)
