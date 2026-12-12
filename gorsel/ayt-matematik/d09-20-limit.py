import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 20: (-3,-1)-(1,3) açık; f(1)=1; (1,3) açık-(3,1) açık; (3,4) dolu-(5,2).
fig, ax = sekil(5.6, 4.4)
eksenler(ax, x=(-3.6, 5.8), y=(-1.8, 4.8))
ax.set_xticks(range(-3, 6)); ax.set_yticks(range(-1, 5))
ax.set_xticklabels([str(v).replace("-", "−") if v != 0 else "" for v in range(-3, 6)])
ax.set_yticklabels([str(v).replace("-", "−") if v != 0 else "" for v in range(-1, 5)])
ax.plot([-3, 1], [-1, 3], color=MAVI); ax.plot([1, 3], [3, 1], color=MAVI); ax.plot([3, 5], [4, 2], color=MAVI)
nokta(ax, -3, -1, renk=MAVI)
nokta(ax, 1, 3, renk=MAVI, dolu=False); nokta(ax, 1, 1, renk=MAVI)
nokta(ax, 3, 1, renk=MAVI, dolu=False); nokta(ax, 3, 4, renk=MAVI); nokta(ax, 5, 2, renk=MAVI)
for (x, y) in [(1, 3), (3, 4)]:
    ax.plot([x, x], [0, y], ls="--", color=SOLUK, lw=1); ax.plot([0, x], [y, y], ls="--", color=SOLUK, lw=1)
ax.text(5.1, 2.3, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
