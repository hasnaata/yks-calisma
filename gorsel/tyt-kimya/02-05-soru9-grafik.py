import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: atom numaraları ardışık beş elementin birinci iyonlaşma enerjileri (F, Ne, Na, Mg, Al; kJ/mol)
ad = ["X", "Y", "Z", "T", "Q"]
deger = [1681, 2081, 496, 738, 578]
fig, ax = sekil(5.4, 3.8)
ax.bar(range(5), deger, width=0.55, color=MAVI_ACIK, edgecolor=MAVI, lw=1.5)
ax.set_xticks(range(5)); ax.set_xticklabels(ad, fontsize=14, fontweight="bold")
ax.set_ylim(0, 2300); ax.set_yticks([0, 500, 1000, 1500, 2000])
ax.set_ylabel("1. iyonlaşma enerjisi (kJ/mol)", fontsize=11.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Atom numarası artar  →", fontsize=11.5, color=SOLUK)
kaydet(fig, __file__)
