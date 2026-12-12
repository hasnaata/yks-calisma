import sys; sys.path.insert(0, "tools")
from cizim import *

# Parça 1, x < 1: y = 3 − (x − 1)²/4; x = −1'de delik (−1, 2), f(−1) = 4; (1, 3) açık uç.
# Parça 2, x ≥ 1: y = 1 + (x − 1)²/4; f(1) = 1; x = 3'te delik (3, 2), f(3) tanımsız.
fig, ax = sekil(6, 4.6)
eksenler(ax, x=(-4.3, 5.0), y=(-2.2, 4.8))
ax.set_aspect("equal")
ax.set_xticks([-3, -1, 1, 3]); ax.set_xticklabels(["−3", "−1", "1", "3"])
ax.set_yticks([-1, 1, 2, 3, 4]); ax.set_yticklabels(["−1", "1", "2", "3", "4"])
x1 = np.linspace(-4.1, 1, 200); ax.plot(x1, 3 - (x1 - 1) ** 2 / 4, color=MAVI)
x2 = np.linspace(1, 4.6, 200); ax.plot(x2, 1 + (x2 - 1) ** 2 / 4, color=MAVI)
for (px, py) in [(-1, 2), (1, 3), (3, 2)]: nokta(ax, px, py, renk=MAVI, dolu=False)
for (px, py) in [(-1, 4), (1, 1), (-3, -1)]: nokta(ax, px, py, renk=MAVI)
for px, py in [(-1, 4), (1, 3), (3, 2)]: ax.plot([px, px], [0, py], ":", color=SOLUK, lw=1.1)
for py in (1, 2, 3, 4): ax.plot([0, 4.3], [py, py], color="none")
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(4.1, 3.0, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
