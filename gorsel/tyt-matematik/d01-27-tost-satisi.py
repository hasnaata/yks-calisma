import sys; sys.path.insert(0, "tools")
from cizim import *

gunler = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]
adet = [40, 55, 35, 60, 50]
fig, ax = sekil(6, 3.6)
renkler = MAVI
ax.bar(range(5), adet, width=0.6, color=renkler, zorder=3)
for i, v in enumerate(adet):
    ax.text(i, v + 1.5, str(v), ha="center", va="bottom", fontsize=12, color=YAZI)
ax.set_xticks(range(5)); ax.set_xticklabels(gunler, fontsize=11)
ax.set_ylim(0, 70); ax.set_yticks(range(0, 71, 10))
ax.set_ylabel("Satılan tost (adet)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7, zorder=0)
kaydet(fig, __file__)
