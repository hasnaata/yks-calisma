import sys; sys.path.insert(0, "tools")
from cizim import *

# y = log2(x) ve y = log2(4x) = 2 + log2(x): çarpım kuralı grafiği 2 birim yukarı kaydırır.
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(-0.6, 8.8), y=(-3.2, 6.2), izgara=True)
ax.set_xticks([1, 2, 4, 8]); ax.set_xticklabels(["1", "2", "4", "8"])
ax.set_yticks([-2, -1, 1, 2, 3, 4, 5]); ax.set_yticklabels(["−2", "−1", "1", "2", "3", "4", "5"])
xs = np.linspace(0.12, 8.6, 300)
ax.plot(xs, np.log2(xs), color=MAVI)
ax.plot(xs, 2 + np.log2(xs), color=YESIL)
for x0 in (1, 4):
    ax.annotate("", xy=(x0, 2 + np.log2(x0)), xytext=(x0, np.log2(x0)),
                arrowprops=dict(arrowstyle="->", color=SARI, lw=1.8))
    nokta(ax, x0, np.log2(x0), renk=MAVI); nokta(ax, x0, 2 + np.log2(x0), renk=YESIL)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(0.45, 0.9, "+2", color=SARI, fontsize=13, fontweight="bold", ha="center")
ax.text(4.15, 2.9, "+2", color=SARI, fontsize=13, fontweight="bold")
ax.text(8.5, 1.9, r"$y=\log_2 x$", color=MAVI, ha="right", fontsize=13, bbox=kutu)
ax.text(7.2, 5.55, r"$y=\log_2 (4x)$", color=YESIL, ha="right", fontsize=13, bbox=kutu)
kaydet(fig, __file__)
