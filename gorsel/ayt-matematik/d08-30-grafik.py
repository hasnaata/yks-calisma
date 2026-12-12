import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 30: f doğru parçaları (0, 2) → (2, 2) → (4, −2) → (6, 0). ∫0^6 f = 4 + 0 − 2 = 2; toplam alan 8.
fig, ax = sekil(6, 3.6)
eksenler(ax, x=(-0.8, 6.9), y=(-2.8, 2.9)); ax.set_aspect("equal")
xs = [1, 2, 3, 4, 5, 6]; ys = [-2, -1, 1, 2]
ax.set_xticks(xs); ax.set_xticklabels([str(v) for v in xs])
ax.set_yticks(ys); ax.set_yticklabels([str(v).replace("-", "−") for v in ys])
X = [0, 2, 4, 6]; Y = [2, 2, -2, 0]
ax.plot(X, Y, color=MAVI)
for x, y in zip(X, Y): nokta(ax, x, y, renk=MAVI)
ax.text(0.9, 2.3, "y = f(x)", color=MAVI, fontsize=12)
kaydet(fig, __file__)
