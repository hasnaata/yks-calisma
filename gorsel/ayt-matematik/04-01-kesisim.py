import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x² − 3 ve y = x − 1; kesişim (−1, −2) ve (2, 1).
fig, ax = sekil(5.0, 4.6)
eksenler(ax, x=(-3.6, 3.6), y=(-3.6, 4.2)); ax.set_aspect("equal")
ax.set_xticks(range(-3, 4)); ax.set_yticks(range(-3, 5))
ax.set_xticklabels(["−3", "", "", "", "1", "2", "3"]); ax.set_yticklabels(["−3", "", "", "", "1", "2", "3", "4"])
xs = np.linspace(-2.65, 2.65, 200); ax.plot(xs, xs**2 - 3, color=MAVI)
xs = np.array([-2.6, 3.5]); ax.plot(xs, xs - 1, color=KIRMIZI)
nokta(ax, -1, -2, "(−1, −2)", dx=-1.95, dy=-0.15, renk=YESIL); nokta(ax, 2, 1, "(2, 1)", dx=0.25, dy=-0.45, renk=YESIL)
ax.text(0.15, 3.55, "y = x² − 3", color=MAVI, fontsize=12.5)
ax.text(1.9, -1.5, "y = x − 1", color=KIRMIZI, fontsize=12.5)
kaydet(fig, __file__)
