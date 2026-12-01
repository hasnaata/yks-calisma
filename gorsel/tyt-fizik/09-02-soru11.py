import sys; sys.path.insert(0, "tools")
from cizim import *

# X: μ = 0,25 kg/m, Y: μ = 1 kg/m. F = 16 N'de vX = 8 m/s, vY = 4 m/s.
fig, ax = sekil(5.4, 3.6)
F = np.linspace(0, 24, 300)
ax.plot(F, np.sqrt(F / 0.25), color=MAVI)
ax.plot(F, np.sqrt(F / 1.0), color=KIRMIZI)
ax.set_xlim(0, 24); ax.set_ylim(0, 11)
ax.set_xticks(range(0, 25, 4)); ax.set_yticks(range(0, 11, 2))
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Yayı geren kuvvet F (N)"); ax.set_ylabel("Atmanın hızı v (m/s)")
ax.text(22, np.sqrt(22 / 0.25) - 0.9, "X", color=MAVI, fontsize=14, fontweight="bold", ha="center")
ax.text(22, np.sqrt(22) + 0.6, "Y", color=KIRMIZI, fontsize=14, fontweight="bold", ha="center")
ax.plot([16, 16], [8, 4], "o", color=YAZI, ms=5, zorder=5)
kaydet(fig, __file__)
