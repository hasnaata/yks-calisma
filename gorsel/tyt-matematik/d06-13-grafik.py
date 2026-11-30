import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, soru 13: f: [−4, 4] → R, köşeler (−4, 0), (−2, 4), (1, −2), (4, 4).
fig, ax = sekil(5.8, 5.2)
eksenler(ax, x=(-5.2, 5.4), y=(-3, 5))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 5)); ax.set_xticklabels(["−4", "−3", "−2", "−1", "", "1", "2", "3", "4"])
ax.set_yticks(range(-2, 5)); ax.set_yticklabels(["−2", "−1", "", "1", "2", "3", "4"])
X = [-4, -2, 1, 4]; Y = [0, 4, -2, 4]
ax.plot(X, Y, color=MAVI, zorder=4)
for xv, yv in zip(X, Y):
    nokta(ax, xv, yv, renk=MAVI)
ax.text(2.6, 4.3, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
