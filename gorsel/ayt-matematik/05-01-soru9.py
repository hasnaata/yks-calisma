import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = −x² + 4x + 5 = −(x + 1)(x − 5). Grafik (−1, 0), (5, 0), (0, 5) noktalarından geçer.
f = lambda t: -t**2 + 4 * t + 5
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(-2.6, 6.6), y=(-4.5, 10.5), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-1.9, 5.9, 300)
ax.plot(xs, f(xs), color=MAVI)
nokta(ax, -1, 0); nokta(ax, 5, 0); nokta(ax, 0, 5)
ax.text(-1.25, 0.35, "−1", ha="right", va="bottom", fontsize=13)
ax.text(5.25, 0.35, "5", ha="left", va="bottom", fontsize=13)
ax.text(-0.15, 5.0, "5", ha="right", va="center", fontsize=13)
ax.text(-0.15, -0.5, "O", ha="right", va="top", fontsize=13)
ax.text(4.3, 8.0, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
