import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (1/3)^x; işaretli nokta (−2, 9) ve (0, 1)
fig, ax = sekil(5.0, 3.8)
eksenler(ax, x=(-3.0, 3.0), y=(-0.8, 10.5), izgara=False)
xs = np.linspace(-2.08, 2.9, 300)
ax.plot(xs, (1 / 3) ** xs, color=MAVI)
ax.plot([-2, -2], [0, 9], ":", color=SOLUK, lw=1.3); ax.plot([-2, -0.45], [9, 9], ":", color=SOLUK, lw=1.3)
nokta(ax, -2, 9, renk=KIRMIZI); nokta(ax, 0, 1, renk=KIRMIZI)
ax.set_xticks([-2]); ax.set_xticklabels(["−2"])
ax.set_yticks([1, 9]); ax.set_yticklabels(["1", "9"])
ax.text(1.0, 2.2, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
