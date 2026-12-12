import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (x + 3)(x − 1) / 2, kollar yukarı. g(x) = −(x + 1)(x − 4) / 2, kollar aşağı.
f = lambda t: (t + 3) * (t - 1) / 2
g = lambda t: -(t + 1) * (t - 4) / 2
fig, ax = sekil(5.8, 4.6)
eksenler(ax, x=(-5.0, 6.0), y=(-4.4, 5.6), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4.9, 3.1, 300); ax.plot(xs, f(xs), color=MAVI)
xs2 = np.linspace(-2.2, 5.3, 300); ax.plot(xs2, g(xs2), color=YESIL)
for r in (-3, -1, 1, 4): nokta(ax, r, 0, renk=YAZI)
ax.text(-3.15, -0.3, "−3", ha="right", va="top", fontsize=12)
ax.text(-1.12, -0.3, "−1", ha="right", va="top", fontsize=12)
ax.text(1.12, -0.3, "1", ha="left", va="top", fontsize=12)
ax.text(4.12, 0.3, "4", ha="left", va="bottom", fontsize=12)
ax.text(3.2, 4.9, "y = f(x)", color=MAVI, fontsize=13, ha="left")
ax.text(4.2, 2.6, "y = g(x)", color=YESIL, fontsize=13, ha="left")
kaydet(fig, __file__)
