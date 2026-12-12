import sys; sys.path.insert(0, "tools")
from cizim import *

# f: (−3, −1) → (−1, 2) → (2, −1).  g(x) = f(x − 3) − 1: (0, −2) → (2, 1) → (5, −2).
fig, ax = sekil(6.2, 3.8)
eksenler(ax, x=(-4.2, 6.2), y=(-3.2, 3.4)); ax.set_aspect("equal")
ax.set_xticks(range(-4, 7)); ax.set_yticks(range(-3, 4))
ax.set_xticklabels(["", "−3", "", "−1", "", "", "2", "", "", "5", ""]); ax.set_yticklabels(["", "−2", "−1", "", "1", "2", ""])
F = ([-3, -1, 2], [-1, 2, -1]); G = ([0, 2, 5], [-2, 1, -2])
ax.plot(*F, color=MAVI); ax.plot(*G, color=KIRMIZI)
for x, y in zip(*F): nokta(ax, x, y, renk=MAVI)
for x, y in zip(*G): nokta(ax, x, y, renk=KIRMIZI)
ax.text(-3.0, 1.9, "f", color=MAVI, fontsize=15, fontweight="bold")
ax.text(3.6, 0.6, "g", color=KIRMIZI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
