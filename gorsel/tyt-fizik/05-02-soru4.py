import sys; sys.path.insert(0, "tools")
from cizim import *

# X ve Y: 30'ar g, 10 °C'den başlıyor; 600 cal ile X 50 °C'ye, Y 30 °C'ye çıkıyor.
fig, ax = sekil(5.2, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 700); ax.set_ylim(0, 60)
ax.set_xticks(range(0, 601, 200)); ax.set_yticks(range(0, 61, 10))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Verilen ısı (cal)"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot([0, 600], [10, 50], color=KIRMIZI); ax.text(615, 50, "X", color=KIRMIZI, fontsize=14, fontweight="bold", va="center")
ax.plot([0, 600], [10, 30], color=MAVI); ax.text(615, 30, "Y", color=MAVI, fontsize=14, fontweight="bold", va="center")
kaydet(fig, __file__)
