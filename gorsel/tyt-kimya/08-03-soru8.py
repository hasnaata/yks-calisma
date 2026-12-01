import sys; sys.path.insert(0, "tools")
from cizim import *

# Beş bölgede ölçülen yağmur suyu pH değerleri (sütun grafiği).
bolge = ["K", "L", "M", "N", "P"]
ph = [5.8, 4.2, 5.6, 3.9, 5.1]
fig, ax = sekil(5.6, 3.8)
ax.bar(bolge, ph, width=0.55, color=MAVI_ACIK, edgecolor=MAVI, lw=1.6)
for x, v in zip(bolge, ph):
    ax.text(x, v + 0.08, f"{v:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=12.5)
ax.set_ylim(0, 7); ax.set_yticks(range(0, 8))
ax.set_ylabel("Yağmur suyunun pH değeri")
ax.set_xlabel("Bölge")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
