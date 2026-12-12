import sys; sys.path.insert(0, "tools")
from cizim import *

# y = 2x, [0, 3] aralığı x = 1'den bölünüyor: sol parça alanı 1, sağ parça alanı 8, toplam 9.
fig, ax = sekil(5, 3.8)
eksenler(ax, x=(-0.4, 3.9), y=(0, 7.3))
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["1", "2", "3"])
ax.set_yticks([2, 4, 6]); ax.set_yticklabels(["2", "4", "6"])
ax.fill_between([0, 1], [0, 2], color=MAVI_ACIK)
ax.fill_between([1, 3], [2, 6], color=YESIL_ACIK)
ax.plot([0, 3.4], [0, 6.8], color=MAVI)
ax.plot([1, 1], [0, 2], color=SARI, lw=1.8, ls="--")
ax.plot([3, 3], [0, 6], color=YESIL, lw=1.4)
ax.text(0.68, 0.45, "1", fontsize=16, color=MAVI, ha="center")
ax.text(2.2, 1.7, "8", fontsize=16, color=YESIL, ha="center")
ax.text(0.2, 5.6, "y = 2x", fontsize=12, color=MAVI)
ax.text(1.08, 3.6, "c = 1", fontsize=12, color=SARI)
kaydet(fig, __file__)
