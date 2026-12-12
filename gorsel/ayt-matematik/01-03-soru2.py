import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 2: f: [−3, 5] → R. Artan (−3, 0) ve (3, 5), azalan (0, 3). Değerler 3 ile −2 arasında.
P = [(-3, -1), (0, 3), (3, -2), (5, 2)]
def parca(p, q, n=120):
    t = np.linspace(0, 1, n); return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * (1 - np.cos(np.pi * t)) / 2
fig, ax = sekil(5.6, 4.2)
eksenler(ax, x=(-4.2, 6.4), y=(-3.0, 4.4), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
for p, q in zip(P, P[1:]):
    xs, ys = parca(p, q); ax.plot(xs, ys, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for x0, y0 in P:
    ax.plot([x0, x0], [0, y0], ":", color=SOLUK, lw=1.2); ax.plot([0, x0], [y0, y0], ":", color=SOLUK, lw=1.2)
for x0, y0 in (P[0], P[-1]): nokta(ax, x0, y0, renk=MAVI)
for x0, s in ((-3, "−3"), (3, "3"), (5, "5")):
    y0 = dict(P)[x0]
    ax.text(x0, -0.25 if y0 > 0 else 0.25, s, ha="center", va="top" if y0 > 0 else "bottom", fontsize=13, bbox=kutu)
for y0, s in ((2, "2"), (-1, "−1"), (-2, "−2")):
    x0 = [p[0] for p in P if p[1] == y0][0]
    ax.text(-0.2 if x0 > 0 else 0.2, y0, s, ha="right" if x0 > 0 else "left", va="center", fontsize=13, bbox=kutu)
ax.text(0.4, 3.08, "3", ha="left", va="bottom", fontsize=13, bbox=kutu)
ax.text(P[-1][0] + 0.2, P[-1][1] + 0.4, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
