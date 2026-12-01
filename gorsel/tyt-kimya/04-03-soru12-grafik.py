import sys; sys.path.insert(0, "tools")
from cizim import *

# 1 atm'de saf su ve tuzlu suyun ısınma eğrileri (aynı başlangıç sıcaklığı, 80 °C)
fig, ax = sekil(5.8, 3.8)
ax.plot([0, 4, 9], [80, 100, 100], color=MAVI, lw=2.6, label="saf su")
ax.plot([0, 4.4, 9], [80, 104, 108], color=KIRMIZI, lw=2.6, ls="--", label="tuzlu su")
ax.set_xlim(0, 9.5); ax.set_ylim(76, 112)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([]); ax.set_yticks([80, 100, 104, 108])
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlabel("Zaman")
ax.legend(loc="lower right", frameon=False, fontsize=11)
for y in (100, 104, 108):
    ax.axhline(y, color=CIZGI, lw=0.7, ls=":", zorder=0)
kaydet(fig, __file__)
