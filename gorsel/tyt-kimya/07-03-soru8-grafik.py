import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: X–Y sıvı karışımının ayrımsal damıtılması, kolon tepesindeki sıcaklık.
fig, ax = sekil(6.0, 3.8)
t = [0, 3, 12, 15, 24]; T = [20, 60, 60, 110, 110]
ax.plot(t, T, color=MAVI, lw=2.6)
ax.set_xlim(0, 25); ax.set_ylim(0, 130)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_yticks([20, 60, 110]); ax.set_xticks([0, 3, 12, 15, 24])
ax.grid(True, axis="y", color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlabel("Zaman (dk)")
kaydet(fig, __file__)
