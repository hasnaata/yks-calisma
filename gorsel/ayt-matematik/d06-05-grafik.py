import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 5: [-4, 4] aralığında tanımlı f; köşeler (-4,-2), (-2,2), (1,-1), (4,2).
P = [(-4, -2), (-2, 2), (1, -1), (4, 2)]
fig, ax = sekil(5.6, 3.9)
eksenler(ax, x=(-5, 5), y=(-3, 3))
ax.set_xticks(range(-4, 5)); ax.set_yticks(range(-2, 3))
ax.set_xticklabels([str(i).replace("-", "−") if i else "" for i in range(-4, 5)])
ax.set_yticklabels([str(i).replace("-", "−") if i else "" for i in range(-2, 3)])
ax.plot(*zip(*P), color=MAVI)
for p in P: nokta(ax, *p, renk=MAVI)
ax.text(4.15, 2.15, "y = f(x)", color=MAVI, fontsize=12, ha="left")
ax.text(-0.25, -0.35, "0", ha="center", va="center", color=SOLUK, fontsize=11)
kaydet(fig, __file__)
