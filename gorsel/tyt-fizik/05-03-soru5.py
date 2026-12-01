import sys; sys.path.insert(0, "tools")
from cizim import *

# 20 g katı X: 0 cal'de 10 °C; 400 cal'de 30 °C (erime başlar); 1600 cal'de erime biter; 2000 cal'de 50 °C
Q = [0, 400, 1600, 2000]; T = [10, 30, 30, 50]
fig, ax = sekil(5.6, 3.8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 2200); ax.set_ylim(0, 60)
ax.set_xticks(range(0, 2001, 400)); ax.set_yticks(range(0, 51, 10))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Verilen ısı (cal)"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot(Q, T, color=MAVI, lw=2.6)
for x, y in zip(Q[1:], T[1:]): ax.plot(x, y, "o", color=YAZI, markersize=5, zorder=5)
kaydet(fig, __file__)
