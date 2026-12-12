import sys; sys.path.insert(0, "tools")
from cizim import *
# Ders: y = sin 2x ile y = 1/2 doğrusu [0, 2π) aralığında 4 noktada kesişir: π/12, 5π/12, 13π/12, 17π/12.
fig, ax = sekil(6.4, 3.2)
eksenler(ax, x=(-0.2, 2 * np.pi + 0.45), y=(-1.35, 1.45), izgara=False)
x = np.linspace(0, 2 * np.pi, 600)
ax.plot(x, np.sin(2 * x), color=MAVI, lw=2.2)
ax.plot([0, 2 * np.pi], [0.5, 0.5], color=KIRMIZI, lw=1.5, ls=(0, (5, 3)))
ax.text(2 * np.pi + 0.05, 0.5, "y = 1/2", color=KIRMIZI, fontsize=11, ha="left", va="center")
ax.text(0.95, 1.2, "y = sin 2x", color=MAVI, fontsize=12, ha="left", va="center")
ks = [1, 5, 13, 17]
for k in ks:
    ax.plot(k * np.pi / 12, 0.5, "o", color=YESIL, markersize=7, zorder=5)
    ax.plot([k * np.pi / 12] * 2, [0, 0.5], color=YESIL, lw=1, ls=":")
ax.set_xticks([k * np.pi / 12 for k in ks] + [2 * np.pi])
ax.set_xticklabels(["π/12", "5π/12", "13π/12", "17π/12", "2π"], fontsize=10)
ax.set_yticks([-1, 1]); ax.set_yticklabels(["−1", "1"], fontsize=10)
ax.plot(2 * np.pi, 0, "o", color=SOLUK, markerfacecolor="white", markersize=6, zorder=5)
kaydet(fig, __file__)
