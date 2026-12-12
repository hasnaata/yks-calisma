import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x², x = 1 noktasında teğet y = 2x − 1. dx = 1 için dy = f'(1)·dx = 2, gerçek değişim Δy = 2² − 1² = 3.
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-0.6, 3.9), y=(-1.4, 5.2), izgara=False)
ax.set_aspect("equal")
ax.set_xticks([1, 2]); ax.set_xticklabels(["1", "2"])
ax.set_yticks([]);
xs = np.linspace(-0.3, 2.25, 200); ax.plot(xs, xs**2, color=MAVI, lw=2.6)
tx = np.array([0.1, 2.5]); ax.plot(tx, 2 * tx - 1, color=SARI, lw=1.8, ls="--")
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
for (px, py) in ((1, 1), (2, 4)):
    ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 1, renk=MAVI); nokta(ax, 2, 4, renk=MAVI)
ax.plot([1, 2], [1, 1], color=YAZI, lw=1.6)
ax.text(1.55, 0.55, "dx = 1", ha="center", fontsize=12, bbox=kutu)
ax.plot([2, 2], [1, 3], color=YESIL, lw=3.2)
ax.text(2.1, 1.9, "dy = 2", color=YESIL, fontsize=12, bbox=kutu)
ax.plot([3.5, 3.5], [1, 4], color=KIRMIZI, lw=1.8)
ax.plot([3.45, 3.55], [1, 1], color=KIRMIZI, lw=1.8); ax.plot([3.45, 3.55], [4, 4], color=KIRMIZI, lw=1.8)
ax.text(3.6, 2.5, "Δy = 3", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(1.55, 4.75, "y = x²", color=MAVI, fontsize=13, ha="right", bbox=kutu)
ax.text(0.15, -1.05, "teğet", color=SARI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
