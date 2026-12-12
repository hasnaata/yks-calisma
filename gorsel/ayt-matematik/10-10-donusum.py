import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.2, 3.6)
eksenler(ax, x=(-0.3, 2 * np.pi + 0.6), y=(-2.9, 5.0))
ticks = [np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi, 3 * np.pi / 2, 2 * np.pi]
ax.set_xticks(ticks); ax.set_xticklabels([])
for t, ad in zip(ticks, ["π/4", "π/2", "3π/4", "π", "3π/2", "2π"]):
    ax.text(t + (0.14 if ad == "3π/2" else 0), -0.25, ad, ha="right" if ad == "3π/2" else "center", va="top", color=SOLUK, fontsize=10,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.5), zorder=6)
ax.set_yticks([-2, -1, 1, 2, 3, 4]); ax.set_yticklabels(["−2", "−1", "1", "2", "3", "4"], fontsize=10)
xs = np.linspace(0, 2 * np.pi, 800)
ax.plot(xs, 3 * np.sin(2 * xs) + 1, color=MAVI)
ax.axhline(1, color=SARI, lw=1.2, ls="--")
ax.text(2 * np.pi + 0.1, 1.15, "y = 1", color=SARI, fontsize=10)
nokta(ax, np.pi / 4, 4, "en büyük 4", dx=0.1, dy=0.15, renk=YESIL)
nokta(ax, 3 * np.pi / 4, -2, "en küçük −2", dx=0.12, dy=-0.45, renk=KIRMIZI)
ax.annotate("", xy=(np.pi, 4.6), xytext=(0, 4.6), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.text(np.pi / 2, 4.65, "periyot π", ha="center", va="bottom", color=MAVI, fontsize=11)
ax.text(4.55, 4.35, "y = 3 sin 2x + 1", color=MAVI, fontsize=12)
kaydet(fig, __file__)
