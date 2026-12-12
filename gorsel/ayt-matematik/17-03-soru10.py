import sys; sys.path.insert(0, "tools")
from cizim import *

# f(x) = (x^2 + bx + c)/(x - 3); x ≠ 3 için f(x) = x + 2, (3, 5) boş nokta.
fig, ax = sekil(4.8, 4.2)
eksenler(ax, x=(-3.6, 5.4), y=(-1.8, 7.2)); ax.set_aspect("equal")
ax.set_xticks(range(-3, 6)); ax.set_yticks(range(-1, 8)); ax.set_xticklabels([]); ax.set_yticklabels([])
xs = np.linspace(-3.4, 4.8, 50); ax.plot(xs, xs + 2, color=MAVI)
nokta(ax, 3, 5, renk=MAVI, dolu=False)
ax.plot([3, 3], [0, 5], ls="--", color=SOLUK, lw=1.2); ax.plot([0, 3], [5, 5], ls="--", color=SOLUK, lw=1.2)
ax.text(-1.6, -0.3, "−2", ha="center", va="top"); ax.text(3, -0.3, "3", ha="center", va="top")
ax.text(-0.2, 2, "2", ha="right", va="center"); ax.text(-0.2, 5, "5", ha="right", va="center")
ax.text(5.2, 2.6, "y = f(x)", color=MAVI, ha="right")
kaydet(fig, __file__)
