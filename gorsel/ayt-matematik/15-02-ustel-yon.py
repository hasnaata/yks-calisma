import sys; sys.path.insert(0, "tools")
from cizim import *

# y = 2^x (artan) ve y = (1/2)^x (azalan). x1 = 1 < x2 = 2 karşılaştırması.
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(-3.2, 3.4), y=(-0.6, 8.6))
ax.set_xticks([-3, -2, -1, 1, 2, 3]); ax.set_xticklabels(["−3", "−2", "−1", "1", "2", "3"])
ax.set_yticks([2, 4, 8]); ax.set_yticklabels(["2", "4", "8"])
xs = np.linspace(-3.1, 3.05, 300)
ax.plot(xs, 2 ** xs, color=MAVI); ax.plot(xs, 0.5 ** xs, color=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for x in (1, 2):
    ax.plot([x, x], [0, 2 ** x], ":", color=MAVI, lw=1.2); nokta(ax, x, 2 ** x, renk=MAVI)
    ax.plot([-x, -x], [0, 2 ** x], ":", color=YESIL, lw=1.2); nokta(ax, -x, 2 ** x, renk=YESIL)
ax.text(2.25, 6.3, "y = 2ˣ\nartan", color=MAVI, fontsize=12, bbox=kutu)
ax.text(-3.05, 6.3, "y = (1/2)ˣ\nazalan", color=YESIL, fontsize=12, bbox=kutu)
ax.text(1.05, 4.6, "1 < 2 ise\n2¹ < 2²", color=MAVI, fontsize=11, bbox=kutu)
nokta(ax, 0, 1, renk=KIRMIZI); ax.text(0.15, 0.55, "(0, 1)", color=KIRMIZI, fontsize=12, va="top", bbox=kutu)
kaydet(fig, __file__)
