import sys; sys.path.insert(0, "tools")
from cizim import *

# y = log2(x) ve y = log4(x) = (1/2) log2(x). x = 16'da değerler 4 ve 2.
fig, ax = sekil(5.8, 4.0)
eksenler(ax, x=(-0.8, 18.5), y=(-2.6, 5.0), izgara=True)
ax.set_xticks([4, 8, 12, 16]); ax.set_xticklabels(["4", "8", "12", "16"])
ax.set_yticks([-2, -1, 1, 2, 3, 4]); ax.set_yticklabels(["−2", "−1", "1", "2", "3", "4"])
xs = np.linspace(0.2, 18.2, 300)
ax.plot(xs, np.log2(xs), color=MAVI)
ax.plot(xs, np.log2(xs) / 2, color=KIRMIZI)
ax.plot([16, 16], [0, 4], ":", color=SOLUK, lw=1.2)
nokta(ax, 16, 4, renk=MAVI); nokta(ax, 16, 2, renk=KIRMIZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(15.6, 4.15, "(16, 4)", color=MAVI, ha="right", fontsize=12, bbox=kutu)
ax.text(16.4, 1.45, "(16, 2)", color=KIRMIZI, ha="left", fontsize=12, bbox=kutu)
ax.text(9.5, 3.55, r"$y=\log_2 x$", color=MAVI, ha="right", fontsize=13, bbox=kutu)
ax.text(10.0, 0.75, r"$y=\log_4 x$", color=KIRMIZI, ha="left", fontsize=13, bbox=kutu)
kaydet(fig, __file__)
