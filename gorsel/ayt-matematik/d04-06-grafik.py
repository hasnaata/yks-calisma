import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 6: f, (0,1), (2,5), (4,3), (6,-1), (8,3) noktalarını birleştiren doğru parçalarından oluşur.
xs = [0, 2, 4, 6, 8]; ys = [1, 5, 3, -1, 3]
fig, ax = sekil(5.8, 4.2)
eksenler(ax, x=(-0.8, 9.2), y=(-2.2, 6.2))
ax.set_xticks(range(0, 9)); ax.set_yticks(range(-2, 7))
ax.set_xticklabels([str(i) if i else "" for i in range(0, 9)])
ax.set_yticklabels([str(i).replace("-", "−") if i else "" for i in range(-2, 7)])
ax.plot(xs, ys, color=MAVI)
for X, Y in zip(xs, ys): nokta(ax, X, Y, renk=MAVI)
ax.text(0.08, -0.15, "0", ha="left", va="top", color=SOLUK, fontsize=11)
ax.text(8.15, 3.35, "y = f(x)", color=MAVI, ha="left", fontsize=12)
kaydet(fig, __file__)
