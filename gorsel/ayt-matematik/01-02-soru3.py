import sys; sys.path.insert(0, "tools")
from cizim import *

# f: [−4, 5] → ℝ, köşeler (−4, −3), (−1, 3), (2, −3), (5, 3). Kökler −2,5; 0,5; 3,5.
# f(x) ≥ 0: [−2,5; 0,5] ∪ [3,5; 5] → tam sayılar −2, −1, 0, 4, 5 (5 tane).
fig, ax = sekil(5.4, 4.0)
eksenler(ax, x=(-5, 6), y=(-4, 4))
ax.set_aspect("equal"); ax.set_xticks(range(-4, 6)); ax.set_yticks(range(-3, 4))
ax.set_xticklabels(["−4", "", "", "−1", "", "", "2", "", "", "5"]); ax.set_yticklabels(["−3", "", "", "", "", "", "3"])
P = [(-4, -3), (-1, 3), (2, -3), (5, 3)]
ax.plot(*zip(*P), color=MAVI)
for px, py in P: nokta(ax, px, py, renk=MAVI)
ax.text(-3.0, 2.2, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
