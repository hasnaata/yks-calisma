import sys; sys.path.insert(0, "tools")
from cizim import *

# f: (−3, 0) → (−1, 4) → (1, −2) → (3, 2), tanım kümesi [−3, 3].
X = [-3, -1, 1, 3]; Y = [0, 4, -2, 2]
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-4.2, 4.2), y=(-3.2, 5.2)); ax.set_aspect("equal")
ax.set_xticks(range(-4, 5)); ax.set_yticks(range(-3, 6))
ax.set_xticklabels(["", "−3", "", "−1", "", "1", "", "3", ""]); ax.set_yticklabels([])
for v, t in [(4, "4"), (2, "2"), (-2, "−2")]: ax.text(0.15, v + 0.12, t, color=SOLUK, fontsize=13, va="bottom")
ax.plot(X, Y, color=MAVI)
for x, y in zip(X, Y): nokta(ax, x, y, renk=MAVI)
for x, y in [(-1, 4), (1, -2), (3, 2)]: ax.plot([x, x], [0, y], ":", color=SOLUK, lw=1.2); ax.plot([0, x], [y, y], ":", color=SOLUK, lw=1.2)
ax.text(1.3, 3.9, "y = f(x)", color=MAVI, fontsize=13)
kaydet(fig, __file__)
