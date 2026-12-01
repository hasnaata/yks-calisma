import sys; sys.path.insert(0, "tools")
from cizim import *

# Boş kap 40 g; 50 cm³ sıvı eklenince toplam 100 g.
fig, ax = sekil(4.8, 3.9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 52); ax.set_ylim(0, 110)
ax.set_xticks(range(0, 51, 10)); ax.set_yticks(range(0, 101, 20))
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Sıvının hacmi (cm³)"); ax.set_ylabel("Toplam kütle (g)")
ax.plot([0, 50], [40, 100], color=MAVI)
ax.plot([0, 50], [40, 100], "o", color=MAVI, markersize=6)
kaydet(fig, __file__)
