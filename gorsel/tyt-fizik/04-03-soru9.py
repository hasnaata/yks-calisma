import sys; sys.path.insert(0, "tools")
from cizim import *

# Yerden düşey yukarı atılan cisim: kinetik enerji yükseklikle doğrusal azalıyor (80 J -> 0, 2 m).
fig, ax = sekil(5, 3.4)
ax.plot([0, 2], [80, 0], color=MAVI, lw=2.4)
ax.set_xlim(0, 2.4); ax.set_ylim(0, 95)
ax.set_xticks([0, 0.5, 1, 1.5, 2]); ax.set_xticklabels(["0", "0,5", "1", "1,5", "2"])
ax.set_yticks([0, 20, 40, 60, 80])
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Yükseklik (m)"); ax.set_ylabel("Kinetik enerji (J)")
kaydet(fig, __file__)
