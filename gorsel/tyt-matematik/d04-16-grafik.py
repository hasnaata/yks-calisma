import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, soru 16: f: [−4, 4] → R, köşeler (−4, 1), (−2, −3), (1, 3), (4, 0).
fig, ax = sekil(5.8, 4.6)
eksenler(ax, x=(-5.2, 5.4), y=(-3.8, 4.2))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 5)); ax.set_xticklabels(["−4", "−3", "−2", "−1", "", "1", "2", "3", "4"])
ax.set_yticks(range(-3, 4)); ax.set_yticklabels(["−3", "−2", "−1", "", "1", "2", "3"])
X = [-4, -2, 1, 4]; Y = [1, -3, 3, 0]
ax.plot(X, Y, color=MAVI, zorder=4)
for xv, yv in zip(X, Y):
    nokta(ax, xv, yv, renk=MAVI)
ax.text(2.7, 2.6, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
