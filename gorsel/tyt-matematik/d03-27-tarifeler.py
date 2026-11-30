import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6, 4.2)
t = [0, 300, 500]
ax.plot(t, [150, 150, 350], color=MAVI, zorder=3)
ax.plot([0, 500], [50, 300], color=KIRMIZI, zorder=3)
ax.text(120, 162, "A tarifesi", color=MAVI, fontsize=12, ha="center", va="bottom")
ax.text(110, 62, "B tarifesi", color=KIRMIZI, fontsize=12, ha="left", va="top")
ax.set_xlim(0, 520); ax.set_ylim(0, 400)
ax.set_xticks(range(0, 501, 100)); ax.set_yticks(range(0, 401, 50))
ax.set_xlabel("Aylık konuşma süresi (dakika)")
ax.set_ylabel("Aylık ücret (TL)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7, zorder=0)
kaydet(fig, __file__)
