import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.2, 3.4)
eksenler(ax, x=(-0.3, 2 * np.pi + 0.7), y=(-1.85, 1.75))
ticks = [np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi]
ax.set_xticks(ticks); ax.set_xticklabels([])
for t, ad in zip(ticks, ["π/2", "π", "3π/2", "2π"]):
    ax.text(t, -1.12, ad, ha="center", va="top", color=SOLUK, fontsize=11)
ax.set_yticks([-1, 1]); ax.set_yticklabels(["−1", "1"], fontsize=11)
xs = np.linspace(0, 2 * np.pi, 600)
ax.plot(xs, np.sin(xs), color=MAVI, label="y = sin x")
ax.plot(xs, np.sin(2 * xs), color=YESIL, label="y = sin 2x")
ax.annotate("", xy=(np.pi, -1.5), xytext=(0, -1.5), arrowprops=dict(arrowstyle="<->", color=YESIL, lw=1.4))
ax.text(np.pi / 2, -1.7, "sin 2x: periyot π", ha="center", va="center", color=YESIL, fontsize=11)
ax.annotate("", xy=(2 * np.pi, 1.3), xytext=(0, 1.3), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.4))
ax.text(np.pi * 1.5, 1.45, "sin x: periyot 2π", ha="center", va="bottom", color=MAVI, fontsize=11)
ax.legend(loc="upper left", fontsize=10.5, frameon=False, bbox_to_anchor=(0.02, 1.2), ncol=2)
kaydet(fig, __file__)
