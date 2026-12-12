import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 3: f: [0, 5] → R, uğrak noktaları (0, 3), (1, 5), (4, −1), (5, 1). [1, 4] için ODH = (−1 − 5)/3 = −2.
P = [(0, 3), (1, 5), (4, -1), (5, 1)]
def parca(p, q, n=120):
    t = np.linspace(0, 1, n); return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * (1 - np.cos(np.pi * t)) / 2
fig, ax = sekil(5.2, 4.0)
eksenler(ax, x=(-1.0, 6.2), y=(-2.2, 6.4), izgara=False)
ax.set_xticks([]); ax.set_yticks([])
for p, q in zip(P, P[1:]):
    xs, ys = parca(p, q); ax.plot(xs, ys, color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
ax.plot([1, 1], [0, 5], ":", color=SOLUK, lw=1.2); ax.plot([0, 1], [5, 5], ":", color=SOLUK, lw=1.2)
ax.plot([4, 4], [0, -1], ":", color=SOLUK, lw=1.2); ax.plot([0, 4], [-1, -1], ":", color=SOLUK, lw=1.2)
nokta(ax, 1, 5, renk=MAVI); nokta(ax, 4, -1, renk=MAVI)
ax.text(1, -0.25, "1", ha="center", va="top", fontsize=13, bbox=kutu)
ax.text(4, 0.25, "4", ha="center", va="bottom", fontsize=13, bbox=kutu)
ax.text(-0.2, 5, "5", ha="right", va="center", fontsize=13, bbox=kutu)
ax.text(-0.2, -1, "−1", ha="right", va="center", fontsize=13, bbox=kutu)
ax.text(5.1, 1.4, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
