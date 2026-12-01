import sys; sys.path.insert(0, "tools")
from cizim import *

# Gaz hâlindeki Y soğutuluyor (eşit sürede eşit ısı veriyor).
# 0-2 dk: 120 -> 80 °C, 2-8 dk: 80 °C, 8-12 dk: 80 -> 20 °C, 12-15 dk: 20 °C, 15-17 dk: 20 -> 0 °C
t = [0, 2, 8, 12, 15, 17]; T = [120, 80, 80, 20, 20, 0]
fig, ax = sekil(5.8, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 18); ax.set_ylim(0, 130)
ax.set_xticks(t); ax.set_yticks([0, 20, 40, 60, 80, 100, 120])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Zaman (dk)"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot(t, T, color=MAVI, lw=2.6)
kaydet(fig, __file__)
