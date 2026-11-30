import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 39: 5 cm ayrıtlı küp, alt yüzü dışındaki 5 yüzü boyanıp 1 cm'lik küplere kesiliyor.
# Tam iki yüzü boyalı: üst 4 ayrıt x 3 = 12, dik 4 ayrıt x 4 = 16, toplam 28.
from itertools import product
n = 5; say = {}
for x, y, z in product(range(n), repeat=3):
    k = (x == 0) + (x == n - 1) + (y == 0) + (y == n - 1) + (z == n - 1); say[k] = say.get(k, 0) + 1
print(say)
k = 0.5 * np.array([np.cos(np.radians(35)), np.sin(np.radians(35))])
P = lambda x, y, z: np.array([x, z]) + y * k
fig, ax = sekil(4.4, 4.2)
ax.set_aspect("equal"); ax.axis("off")
yuz = lambda Q, r: ax.add_patch(patches.Polygon(Q, closed=True, facecolor=r, edgecolor="none"))
yuz([P(0, 0, 0), P(n, 0, 0), P(n, 0, n), P(0, 0, n)], KIRMIZI_ACIK)
yuz([P(n, 0, 0), P(n, n, 0), P(n, n, n), P(n, 0, n)], "#f6d9d5")
yuz([P(0, 0, n), P(n, 0, n), P(n, n, n), P(0, n, n)], "#f9e1dd")
for i in range(n + 1):
    for X, Y in ((P(i, 0, 0), P(i, 0, n)), (P(0, 0, i), P(n, 0, i)), (P(n, i, 0), P(n, i, n)), (P(n, 0, i), P(n, n, i)),
                 (P(i, 0, n), P(i, n, n)), (P(0, i, n), P(n, i, n))):
        kenar = i in (0, n)
        ax.plot(*zip(X, Y), color=YAZI if kenar else SOLUK, lw=2.0 if kenar else 0.9)
ax.plot([-1.0, n + k[0] * n + 1.0], [0, 0], color=SARI, lw=3)
ax.text(n + k[0] * n + 0.9, -0.2, "masa", ha="right", va="top", color=SARI, fontsize=12)
ax.text(n / 2, -0.25, "5 cm", ha="center", va="top")
ax.set_xlim(-1.2, n + k[0] * n + 1.2); ax.set_ylim(-1.2, n + k[1] * n + 0.5)
kaydet(fig, __file__)
