import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 6: f: [−5, 6] → R, kırık doğru (−5, −2), (−2, 3), (1, −1), (3, 2), (6, 0).
# Artan aralıklar: [−5, −2] ve [1, 3] (uzunluklar 3 + 2 = 5); en büyük değer 3. Cevap 5 + 3 = 8.
P = [(-5, -2), (-2, 3), (1, -1), (3, 2), (6, 0)]
fig, ax = sekil(6, 4.2)
eksenler(ax, x=(-6, 7), y=(-3, 4)); ax.set_aspect("equal")
xs = [-5, -2, 1, 3, 6]; ys = [-2, -1, 2, 3]
ax.set_xticks(xs); ax.set_xticklabels(["−5", "−2", "", "3", "6"])
ax.text(1, 0.25, "1", ha="center", va="bottom", color=SOLUK, fontsize=13)
ax.set_yticks(ys); ax.set_yticklabels([str(v).replace("-", "−") for v in ys])
ax.plot(*zip(*P), color=MAVI)
for x, y in P:
    nokta(ax, x, y, renk=MAVI)
    ax.plot([x, x], [0, y], ":", color=SOLUK, lw=1.1); ax.plot([0, x], [y, y], ":", color=SOLUK, lw=1.1)
ax.text(-4.3, 1.4, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
