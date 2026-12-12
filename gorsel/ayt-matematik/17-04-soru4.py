import sys; sys.path.insert(0, "tools")
from cizim import *

# f: [-3, 5] -> R
# [-3,-1): y = x + 3 (sol limit -1'de 2), f(-1) = -1; [-1, 2]: y = x, ama f(1) = 3 (tek nokta);
# [2, 3): y = 4 - x (2'de köşe, sürekli), 3'te sol limit 1; f(3) = 3; [3, 5]: y = 3.
fig, ax = sekil(5.4, 4.2)
eksenler(ax, x=(-3.6, 5.6), y=(-1.8, 3.9)); ax.set_aspect("equal")
ax.set_xticks(range(-3, 6)); ax.set_yticks(range(-1, 4)); ax.set_xticklabels([]); ax.set_yticklabels([])
ax.plot([-3, -1], [0, 2], color=MAVI); nokta(ax, -3, 0, renk=MAVI); nokta(ax, -1, 2, renk=MAVI, dolu=False)
ax.plot([-1, 2], [-1, 2], color=MAVI); nokta(ax, -1, -1, renk=MAVI)
nokta(ax, 1, 1, renk=MAVI, dolu=False); nokta(ax, 1, 3, renk=MAVI)
ax.plot([2, 3], [2, 1], color=MAVI); nokta(ax, 3, 1, renk=MAVI, dolu=False)
ax.plot([3, 5], [3, 3], color=MAVI); nokta(ax, 3, 3, renk=MAVI); nokta(ax, 5, 3, renk=MAVI)
for x in (-3, -1, 1, 2, 3, 5):
    ax.text(x - (0.3 if x == -1 else 0), -0.25, str(x).replace("-", "−"), ha="center", va="top", fontsize=12)
for y in (-1, 1, 2, 3):
    ax.text(-0.2, y, str(y).replace("-", "−"), ha="right", va="center", fontsize=12)
ax.text(4.9, 3.25, "y = f(x)", color=MAVI, ha="right", va="bottom", fontsize=12)
kaydet(fig, __file__)
