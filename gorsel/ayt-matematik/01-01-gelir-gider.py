import sys; sys.path.insert(0, "tools")
from cizim import *

# Gelir G(x) = 100x, gider C(x) = 6000 + 40x. Başabaş: x = 100, tutar 10 000 TL.
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(0, 215), y=(0, 21500), izgara=True)
ax.set_xticks([50, 100, 150, 200]); ax.set_xticklabels(["50", "100", "150", "200"])
ax.set_yticks([5000, 10000, 15000, 20000]); ax.set_yticklabels(["5000", "10 000", "15 000", "20 000"])
xs = np.linspace(0, 200, 50)
ax.plot(xs, 100 * xs, color=MAVI); ax.plot(xs, 6000 + 40 * xs, color=KIRMIZI)
sol = xs <= 100; sag = xs >= 100
ax.fill_between(xs[sol], 100 * xs[sol], 6000 + 40 * xs[sol], color=KIRMIZI_ACIK)
ax.fill_between(xs[sag], 6000 + 40 * xs[sag], 100 * xs[sag], color=YESIL_ACIK)
ax.plot([100, 100], [0, 10000], ":", color=SOLUK, lw=1.2)
nokta(ax, 100, 10000, renk=YAZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(96, 11200, "başabaş", fontsize=12, ha="right", bbox=kutu)
ax.text(185, 19200, "gelir", color=MAVI, fontsize=13, ha="right", fontweight="bold")
ax.text(195, 12300, "gider", color=KIRMIZI, fontsize=13, ha="center", fontweight="bold")
ax.text(168, 14700, "kâr", color=YESIL, fontsize=12, ha="center")
ax.text(45, 6700, "zarar", color=KIRMIZI, fontsize=12, ha="center")
ax.text(213, 900, "ürün", ha="right", fontsize=12, color=SOLUK)
ax.text(5, 20800, "TL", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
