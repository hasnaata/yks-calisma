import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC üçgeni: A(1, 1), B(5, 1), C(5, 4). |AB| = 4, |BC| = 3, |AC| = 5.
fig, ax = sekil(4.8, 3.6)
eksenler(ax, x=(-0.8, 6.4), y=(-0.8, 5.0))
ax.set_aspect("equal")
ax.set_xticks(range(0, 7)); ax.set_xticklabels(["", "1", "", "", "", "5", ""])
ax.set_yticks(range(0, 5)); ax.set_yticklabels(["", "1", "", "", "4"])
xs, ys = [1, 5, 5, 1], [1, 1, 4, 1]
ax.fill(xs, ys, color=MAVI_ACIK); ax.plot(xs, ys, color=MAVI)
for (x, y), ad, (dx, dy) in (((1, 1), "A", (-0.35, 0.1)), ((5, 1), "B", (0.15, -0.4)), ((5, 4), "C", (0.15, 0.1))):
    nokta(ax, x, y, renk=MAVI); ax.text(x + dx, y + dy, ad, color=MAVI, fontsize=13)
ax.text(-0.2, -0.45, "O", fontsize=12, ha="right")
kaydet(fig, __file__)
