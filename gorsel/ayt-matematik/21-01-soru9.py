import sys; sys.path.insert(0, "tools")
from cizim import *

# Parçalı doğrusal f: (0, 1), (2, 5), (4, 3), (6, 3).
fig, ax = sekil(5, 3.6)
eksenler(ax, x=(0, 7), y=(0, 6))
ax.set_xticks([1, 2, 3, 4, 5, 6]); ax.set_xticklabels(["", "2", "", "4", "", "6"])
ax.set_yticks([1, 2, 3, 4, 5]); ax.set_yticklabels(["1", "", "3", "", "5"])
xs = [0, 2, 4, 6]; ys = [1, 5, 3, 3]
ax.plot(xs, ys, color=MAVI)
for x, y in zip(xs, ys):
    nokta(ax, x, y, renk=MAVI)
ax.plot([2, 2], [0, 5], ":", color=SOLUK, lw=1.2); ax.plot([0, 2], [5, 5], ":", color=SOLUK, lw=1.2)
ax.plot([4, 4], [0, 3], ":", color=SOLUK, lw=1.2); ax.plot([0, 4], [3, 3], ":", color=SOLUK, lw=1.2)
ax.plot([6, 6], [0, 3], ":", color=SOLUK, lw=1.2)
ax.text(5.0, 3.35, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
