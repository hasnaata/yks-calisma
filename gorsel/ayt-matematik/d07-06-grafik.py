import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 6: f: [-3, 7] -> R, doğru parçaları: (-3,2) (0,5) (3,-1) (5,-1) (7,3).
P = [(-3, 2), (0, 5), (3, -1), (5, -1), (7, 3)]
fig, ax = sekil(6, 4.2)
eksenler(ax, x=(-4, 8), y=(-2.5, 6.2))
ax.set_xticks(range(-3, 8)); ax.set_yticks(range(-2, 7))
ax.set_xticklabels([str(t).replace("-", "−") if t else "" for t in range(-3, 8)])
ax.set_yticklabels([str(t).replace("-", "−") if t else "" for t in range(-2, 7)])
ax.plot(*zip(*P), color=MAVI)
for X in P: nokta(ax, *X, renk=MAVI)
ax.text(0.15, -0.45, "O", color=SOLUK, fontsize=11)
ax.text(1.0, 4.6, "y = f(x)", color=MAVI)
kaydet(fig, __file__)
