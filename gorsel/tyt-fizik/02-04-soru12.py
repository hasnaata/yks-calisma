import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 12: suyun yüzey geriliminin sıcaklıkla değişimi (ölçülmüş değerler, mN/m)
T = [0, 20, 40, 60, 80, 100]
g = [75.6, 72.8, 69.6, 66.2, 62.6, 58.9]
fig, ax = sekil(5.6, 3.6)
ax.plot(T, g, color=MAVI, marker="o", markersize=6)
ax.set_xlim(0, 105); ax.set_ylim(0, 85)
ax.set_xticks(T); ax.set_yticks([0, 20, 40, 60, 80])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Sıcaklık (°C)")
ax.set_ylabel("Yüzey gerilimi (mN/m)")
kaydet(fig, __file__)
