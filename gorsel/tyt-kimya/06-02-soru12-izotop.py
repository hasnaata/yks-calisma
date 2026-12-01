import sys; sys.path.insert(0, "tools")
from cizim import *

# Magnezyum izotopları: Mg-24 %80, Mg-25 %10, Mg-26 %10
fig, ax = sekil(5.4, 3.7)
x, y = [24, 25, 26], [80, 10, 10]
ax.bar(x, y, width=0.6, color=MAVI_ACIK, edgecolor=MAVI, lw=1.8)
for xi, yi in zip(x, y):
    ax.text(xi, yi + 2, f"%{yi}", ha="center", fontsize=13, color=MAVI, fontweight="bold")
ax.set_xlim(23.2, 26.8); ax.set_ylim(0, 92)
ax.set_xticks(x); ax.set_xticklabels(["$^{24}$Mg", "$^{25}$Mg", "$^{26}$Mg"])
ax.set_yticks([0, 20, 40, 60, 80])
ax.set_xlabel("İzotop"); ax.set_ylabel("Doğada bulunma (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
