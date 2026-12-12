import sys; sys.path.insert(0, "tools")
from cizim import *

# f: R → R. Yerel maks. (−3, 2) ve (2, 5), yerel min. (−1, −2). Grafik iki uçta aşağı iner.
P = [(-5, -3.5), (-3, 2), (-1, -2), (2, 5), (4.6, -3.5)]
def f(t):
    t = np.asarray(t, dtype=float); y = np.zeros_like(t)
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        m = (t >= x1) & (t <= x2); u = (t[m] - x1) / (x2 - x1)
        y[m] = y1 + (y2 - y1) * (1 - np.cos(np.pi * u)) / 2
    return y
fig, ax = sekil(6.0, 4.2)
eksenler(ax, x=(-5.4, 5.4), y=(-3.8, 6.2), izgara=True)
ax.set_xticks(range(-5, 6)); ax.set_yticks(range(-3, 7)); ax.set_xticklabels([]); ax.set_yticklabels([])
xs = np.linspace(-4.75, 4.35, 400); ax.plot(xs, f(xs), color=MAVI)
for x0, y0 in ((-3, 2), (2, 5), (-1, -2)):
    ax.plot([x0, x0], [0, y0], "--", color=SOLUK, lw=1); ax.plot([0, x0], [y0, y0], "--", color=SOLUK, lw=1)
ax.text(-3, -0.25, "−3", ha="center", va="top", fontsize=12)
ax.text(-1, 0.25, "−1", ha="center", va="bottom", fontsize=12)
ax.text(2, -0.25, "2", ha="center", va="top", fontsize=12)
ax.text(0.15, 2, "2", ha="left", va="center", fontsize=12)
ax.text(-0.15, 5, "5", ha="right", va="center", fontsize=12)
ax.text(0.15, -2, "−2", ha="left", va="center", fontsize=12)
ax.text(3.3, 5.2, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
