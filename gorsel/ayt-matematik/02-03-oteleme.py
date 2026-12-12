import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x² parabolü 2 birim sağa, 3 birim aşağı: y = (x − 2)² − 3
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-3, 5), y=(-4.5, 6))
ax.set_xticks(range(-2, 5)); ax.set_yticks(range(-4, 7))
ax.set_xticklabels(["−2", "−1", "", "1", "2", "3", "4"]); ax.set_yticklabels(["−4", "−3", "−2", "−1", "", "1", "2", "3", "4", "5", "6"])
ax.tick_params(labelsize=10)
xs = np.linspace(-2.45, 2.45, 200); ax.plot(xs, xs**2, color=SOLUK, lw=1.8)
xs = np.linspace(-0.45, 4.45, 200); ax.plot(xs, (xs - 2)**2 - 3, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
nokta(ax, 0, 0, renk=SOLUK); nokta(ax, 2, -3, renk=KIRMIZI)
ax.annotate("", xy=(1.9, -2.85), xytext=(0.1, -0.1), arrowprops=dict(arrowstyle="->", color=SARI, lw=1.8))
ax.text(2.15, -1.1, "2 sağa\n3 aşağı", color=SARI, fontsize=11, va="top", bbox=kutu)
ax.text(2.2, -3.6, "T(2, −3)", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(-1.85, 5.3, "y = x²", color=SOLUK, fontsize=12, bbox=kutu)
ax.text(3.0, 4.6, "y = (x − 2)² − 3", color=MAVI, fontsize=12, ha="center", bbox=kutu)
kaydet(fig, __file__)
