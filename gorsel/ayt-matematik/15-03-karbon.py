import sys; sys.path.insert(0, "tools")
from cizim import *

# Kalan C-14 oranı y = (1/2)^(x/5730). Her 5730 yılda yarıya iner.
fig, ax = sekil(6, 3.9)
eksenler(ax, x=(0, 25000), y=(0, 1.15))
T = 5730
ax.set_xticks([T, 2 * T, 3 * T]); ax.set_xticklabels(["5730", "11 460", "17 190"])
ax.set_yticks([0.125, 0.25, 0.5, 1]); ax.set_yticklabels(["1/8", "1/4", "1/2", "1"])
xs = np.linspace(0, 24000, 300); ax.plot(xs, 0.5 ** (xs / T), color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for k in (1, 2, 3):
    y = 0.5 ** k
    ax.plot([k * T, k * T], [0, y], ":", color=SOLUK, lw=1.2); ax.plot([0, k * T], [y, y], ":", color=SOLUK, lw=1.2)
    nokta(ax, k * T, y, renk=MAVI)
nokta(ax, 0, 1, renk=YESIL)
ax.text(9000, 0.78, r"$y = \left(\frac{1}{2}\right)^{x/5730}$", color=MAVI, fontsize=14, bbox=kutu)
ax.text(24800, 0.2, "x (yıl)", ha="right", fontsize=12, color=SOLUK)
ax.text(300, 1.1, "y (kalan oran)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
