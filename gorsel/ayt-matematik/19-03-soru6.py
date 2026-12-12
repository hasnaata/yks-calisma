import sys; sys.path.insert(0, "tools")
from cizim import *

# f'(x) = 0,25(x + 2)(x − 1)²(x − 3). İşaret: + | − | − | + .
fig, ax = sekil(5.6, 3.8)
eksenler(ax, x=(-3.0, 4.3), y=(-5.5, 5.5))
ax.set_xticks([-2, 1, 3]); ax.set_xticklabels(["", "1", ""])
ax.set_yticks([])
xs = np.linspace(-2.75, 3.95, 400)
ys = 0.25 * (xs + 2) * (xs - 1)**2 * (xs - 3)
m = ys < 5.2
ax.plot(xs[m], ys[m], color=MAVI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-2.15, -0.9, "−2", color=SOLUK, fontsize=13, ha="right", bbox=kutu)
ax.text(3.15, -0.9, "3", color=SOLUK, fontsize=13, bbox=kutu)
for k in (-2, 1, 3): nokta(ax, k, 0, renk=YAZI)
ax.text(-1.0, 4.0, "y = f′(x)", color=MAVI, fontsize=13, bbox=kutu)
kaydet(fig, __file__)
