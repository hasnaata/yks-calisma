import sys; sys.path.insert(0, "tools")
from cizim import *

# y = 4^x ve y = (1/4)^x; x = t doğrusu (t > 0) eğrileri P ve Q'da kesiyor (şekilde t = 1)
fig, ax = sekil(5.2, 3.8)
eksenler(ax, x=(-1.9, 1.9), y=(-0.5, 5.6), izgara=False)
xs = np.linspace(-1.85, 1.85, 300)
for t, ad, renk in ((4.0, "y = 4ˣ", MAVI), (0.25, "y = (1/4)ˣ", YESIL)):
    ys = t ** xs; m = ys <= 5.4
    ax.plot(xs[m], ys[m], color=renk)
ax.text(1.28, 5.2, "y = 4ˣ", color=MAVI, fontsize=12, ha="left")
ax.text(-1.28, 5.2, "y = (1/4)ˣ", color=YESIL, fontsize=12, ha="right")
ax.vlines(1, -0.3, 5.0, colors=SARI, linestyles="--", lw=1.6)
ax.text(1.05, -0.35, "x = t", color=SARI, fontsize=12, va="top")
nokta(ax, 1, 4, ad="P", dx=0.08, dy=0.1, renk=KIRMIZI); nokta(ax, 1, 0.25, ad="Q", dx=0.08, dy=0.15, renk=KIRMIZI)
ax.set_xticks([]); ax.set_yticks([1]); ax.set_yticklabels(["1"])
kaydet(fig, __file__)
