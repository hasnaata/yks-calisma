import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = x + 1, [1, 3]: dik yamuk, paralel kenarlar f(1) = 2 ve f(3) = 4, yükseklik 2, alan 6.
fig, ax = sekil(5, 3.6)
eksenler(ax, x=(-1.3, 4.2), y=(0, 5.3))
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["1", "2", "3"])
ax.set_yticks([1, 2, 3, 4]); ax.set_yticklabels(["", "2", "", "4"])
ax.fill_between([1, 3], [2, 4], color=SARI_ACIK)
ax.plot([-1, 4], [0, 5], color=MAVI)
ax.plot([1, 1], [0, 2], color=SARI, lw=1.6); ax.plot([3, 3], [0, 4], color=SARI, lw=1.6)
ax.plot([0, 1], [2, 2], ":", color=SOLUK, lw=1.1); ax.plot([0, 3], [4, 4], ":", color=SOLUK, lw=1.1)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(1.08, 0.35, "f(1) = 2", ha="left", fontsize=12, color=SARI, bbox=kutu)
ax.text(3.08, 1.8, "f(3) = 4", ha="left", fontsize=12, color=SARI, bbox=kutu)
ax.text(2.05, 1.7, "A = 6", ha="center", fontsize=14, color=SARI)
ax.text(3.35, 4.75, "y = x + 1", fontsize=12, color=MAVI, ha="right")
kaydet(fig, __file__)
