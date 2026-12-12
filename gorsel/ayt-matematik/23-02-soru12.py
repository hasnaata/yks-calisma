import sys; sys.path.insert(0, "tools")
from cizim import *

# Merkez (5, 4), r = 5: y eksenine (0, 4)'te teğet, x eksenini (2, 0) ve (8, 0)'da keser.
fig, ax = sekil(5.4, 4.6)
eksenler(ax, x=(-2.0, 11.0), y=(-1.8, 9.8), izgara=False)
ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(5 + 5 * np.cos(t), 4 + 5 * np.sin(t), color=MAVI)
nokta(ax, 0, 4, "(0, 4)", dx=-1.8, dy=0.35, renk=YAZI)
nokta(ax, 2, 0, "(2, 0)", dx=-0.5, dy=-0.85, renk=YAZI)
nokta(ax, 8, 0, "B", dx=0.2, dy=-0.8, renk=KIRMIZI)
kaydet(fig, __file__)
