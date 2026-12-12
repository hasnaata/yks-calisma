import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.2, 3.0)
eksenler(ax, x=(-0.3, 2 * np.pi + 0.7), y=(-1.6, 1.5))
ticks = [np.pi / 6, np.pi / 2, 5 * np.pi / 6, np.pi, 3 * np.pi / 2, 2 * np.pi]
ax.set_xticks(ticks); ax.set_xticklabels([])
for t, ad in zip(ticks, ["π/6", "π/2", "5π/6", "π", "3π/2", "2π"]):
    ax.text(t, -1.12, ad, ha="center", va="top", color=SOLUK, fontsize=10)
ax.set_yticks([-1, 0.5, 1]); ax.set_yticklabels(["−1", "1/2", "1"], fontsize=10)
xs = np.linspace(0, 2 * np.pi, 800)
ax.plot(xs, np.sin(xs), color=MAVI)
ax.axhline(0.5, color=KIRMIZI, lw=1.6)
for t in (np.pi / 6, 5 * np.pi / 6):
    ax.plot([t, t], [0, 0.5], color=KIRMIZI, lw=1, ls="--")
    nokta(ax, t, 0.5, renk=KIRMIZI)
ax.text(4.3, 0.65, "y = 1/2", color=KIRMIZI, fontsize=11)
ax.text(1.4, -0.6, "y = sin x", color=MAVI, fontsize=11)
kaydet(fig, __file__)
