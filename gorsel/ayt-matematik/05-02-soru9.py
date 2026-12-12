import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (x + 3)(x − 1) parabol, g(x) = x − 2 doğru.
f = lambda t: (t + 3) * (t - 1)
g = lambda t: t - 2
fig, ax = sekil(5.6, 4.4)
eksenler(ax, x=(-5.2, 4.2), y=(-5.5, 7.5), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-5.0, 2.9, 300)
ax.plot(xs, f(xs), color=MAVI)
xl = np.linspace(-3.2, 4.0, 50)
ax.plot(xl, g(xl), color=YESIL)
for r in (-3, 1, 2): nokta(ax, r, 0)
ax.text(-3.2, 0.35, "−3", ha="right", va="bottom", fontsize=13)
ax.text(0.85, 0.35, "1", ha="right", va="bottom", fontsize=13)
ax.text(2.15, -0.35, "2", ha="left", va="top", fontsize=13)
ax.text(-0.15, -0.35, "O", ha="right", va="top", fontsize=13)
ax.text(2.75, 5.6, "y = f(x)", color=MAVI, fontsize=13)
ax.text(2.9, 2.2, "y = g(x)", color=YESIL, fontsize=13)
kaydet(fig, __file__)
