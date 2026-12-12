import sys; sys.path.insert(0, "tools")
from cizim import *

# Dersteki örnek: f(x) = x^2 + 2, g(x) = x, [0, 3]
fig, ax = sekil(5.6, 4.4)
eksenler(ax, x=(-0.8, 4.0), y=(-0.8, 12.5))
ax.set_xticks([1, 2, 3]); ax.set_yticks([2, 4, 6, 8, 10])
ax.set_xticklabels(["1", "2", "3"]); ax.set_yticklabels(["2", "4", "6", "8", "10"])
xs = np.linspace(-0.3, 3.25, 200)
f = xs**2 + 2; g = xs
ax.plot(xs, f, color=MAVI); ax.plot(xs, g, color=YESIL)
xa = np.linspace(0, 3, 200)
ax.fill_between(xa, xa, xa**2 + 2, color=MAVI_ACIK, alpha=0.95)
ax.fill_between(xa, 0, xa, color=SARI_ACIK, alpha=0.95)
ax.plot([3, 3], [0, 11], color=SOLUK, lw=1.2, ls="--")
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.85)
ax.text(1.6, 5.2, "A", color=MAVI, fontsize=16, ha="center", fontweight="bold")
ax.text(2.25, 0.7, "A₁", color=SARI, fontsize=15, ha="center", fontweight="bold")
ax.text(3.3, 11.6, "f(x) = x² + 2", color=MAVI, fontsize=12, ha="right", bbox=kutu)
ax.text(3.3, 2.4, "g(x) = x", color=YESIL, fontsize=12, ha="left", bbox=kutu)
ax.text(3.08, 6.5, "x = 3", color=SOLUK, fontsize=12, ha="left", bbox=kutu)
kaydet(fig, __file__)
