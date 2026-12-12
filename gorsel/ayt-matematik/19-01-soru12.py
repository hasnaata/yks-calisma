import sys; sys.path.insert(0, "tools")
from cizim import *

# f: (−4, 4) → R, f'(x) = −(x + 4)(x + 1)(x − 3) / 6. Kökler −4 (uç), −1, 3.
g = lambda t: -(t + 4) * (t + 1) * (t - 3) / 6
fig, ax = sekil(6.0, 4.4)
eksenler(ax, x=(-4.8, 5.0), y=(-7.4, 4.4), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
xs = np.linspace(-4, 4, 300); ax.plot(xs, g(xs), color=SARI)
nokta(ax, -4, 0, renk=SARI, dolu=False); nokta(ax, 4, g(4), renk=SARI, dolu=False)
for x0, xl, s, va, dy in ((-4, -4, "−4", "bottom", 0.3), (-1, -1.25, "−1", "bottom", 0.3), (3, 2.75, "3", "top", -0.3), (4, 4, "4", "bottom", 0.3)):
    ax.plot([x0, x0], [-0.15, 0.15], color=SOLUK, lw=1.2)
    ax.text(xl, dy, s, ha="center", va=va, fontsize=12)
ax.plot([4, 4], [0, g(4)], "--", color=SOLUK, lw=1)
ax.text(-0.15, -0.3, "O", ha="right", va="top", fontsize=12)
ax.text(1.2, 3.9, "y = f′(x)", color=SARI, fontsize=13)
kaydet(fig, __file__)
