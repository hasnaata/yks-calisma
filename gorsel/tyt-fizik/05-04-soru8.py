import sys; sys.path.insert(0, "tools")
from cizim import *

# X: 80 °C → 60 °C, Y: 20 °C → 60 °C (C_X = 2 C_Y).
fig, ax = sekil(5.4, 3.9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
t = np.linspace(0, 10, 200); k = np.exp(-t / 1.8)
ax.set_xlim(0, 11); ax.set_ylim(0, 90)
ax.set_yticks(range(0, 91, 20)); ax.set_xticks([])
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Zaman"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot(t, 60 + 20 * k, color=KIRMIZI); ax.plot(t, 60 - 40 * k, color=MAVI)
ax.text(0.25, 84, "X", color=KIRMIZI, fontsize=14, fontweight="bold")
ax.text(0.25, 10, "Y", color=MAVI, fontsize=14, fontweight="bold")
kaydet(fig, __file__)
