import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, soru 30: bir kargo şubesinin beş iş gününde teslim ettiği paket sayıları.
GUNLER = ["Pzt", "Salı", "Çarş", "Perş", "Cuma"]
SAYI = [120, 90, 150, 60, 180]
fig, ax = sekil(6, 4.4)
for i, s in enumerate(SAYI):
    ax.bar(i, s, width=0.6, color=MAVI_ACIK, edgecolor=MAVI, lw=1.4, zorder=3)
    ax.hlines(s, -0.7, i - 0.3, color=SOLUK, lw=0.8, ls=":", zorder=1)
ax.set_xticks(range(len(GUNLER))); ax.set_xticklabels(GUNLER)
ax.set_yticks([0, 30, 60, 90, 120, 150, 180])
ax.set_xlim(-0.7, len(GUNLER) - 0.4); ax.set_ylim(0, 200)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_ylabel("Paket sayısı")
kaydet(fig, __file__)
