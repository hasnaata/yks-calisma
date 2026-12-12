import sys; sys.path.insert(0, "tools")
from cizim import *

# f: [−4, 4] → ℝ, köşeler (−4, −2), (−1, 1), (2, −2), (4, 2). Kökler −2, 0, 3.
# x·f(x) < 0: (−2, 0) ∪ (0, 3) → tam sayılar −1, 1, 2; toplam 2.
fig, ax = sekil(5.2, 3.8)
eksenler(ax, x=(-5, 5), y=(-3, 3))
ax.set_aspect("equal"); ax.set_xticks(range(-4, 5)); ax.set_yticks(range(-2, 3))
ax.set_xticklabels(["−4", "", "", "−1", "", "", "2", "", "4"]); ax.set_yticklabels(["−2", "", "", "", "2"])
P = [(-4, -2), (-1, 1), (2, -2), (4, 2)]
ax.plot(*zip(*P), color=MAVI)
for px, py in P: nokta(ax, px, py, renk=MAVI)
ax.text(3.0, 2.2, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
