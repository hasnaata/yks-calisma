import sys; sys.path.insert(0, "tools")
from cizim import *

# K, L, M makinelerine verilen enerji ve makinelerin yaptığı faydalı iş.
ad = ["K", "L", "M"]; ver = [400, 300, 600]; fay = [200, 240, 360]
fig, ax = sekil(5.6, 3.6)
x = np.arange(3); w = 0.36
ax.bar(x - w / 2, ver, w, color=MAVI_ACIK, edgecolor=MAVI, lw=1.2, label="Verilen enerji")
ax.bar(x + w / 2, fay, w, color=YESIL, label="Faydalı iş")
ax.set_xticks(x); ax.set_xticklabels(ad, fontsize=14)
ax.set_yticks(range(0, 701, 100)); ax.set_ylim(0, 700); ax.set_ylabel("Enerji (J)")
ax.grid(True, axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=11, loc="upper left")
kaydet(fig, __file__)
