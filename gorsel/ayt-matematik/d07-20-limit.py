import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 20: (−4, −1) dolu → (−1, 3) boş; f(−1) = 1; (−1, 0) boş → (2, 3) boş; f(2) = 1; (2, 3) boş → (5, 0) dolu.
# lim f = 1 olan a değerleri: −2,5; 0; 4 (üç tane). x = −1'de limit yok, x = 2'de limit 3.
fig, ax = sekil(6, 4)
eksenler(ax, x=(-4.8, 5.8), y=(-1.8, 3.9)); ax.set_aspect("equal")
xs = [-4, -3, -2, -1, 1, 2, 3, 4, 5]; ys = [-1, 1, 2, 3]
ax.set_xticks(xs); ax.set_xticklabels([str(v).replace("-", "−") for v in xs])
ax.set_yticks(ys); ax.set_yticklabels([str(v).replace("-", "−") for v in ys])
for P, Q in (((-4, -1), (-1, 3)), ((-1, 0), (2, 3)), ((2, 3), (5, 0))):
    ax.plot(*zip(P, Q), color=MAVI)
nokta(ax, -4, -1, renk=MAVI); nokta(ax, -1, 3, renk=MAVI, dolu=False); nokta(ax, -1, 1, renk=MAVI)
nokta(ax, -1, 0, renk=MAVI, dolu=False); nokta(ax, 2, 3, renk=MAVI, dolu=False); nokta(ax, 2, 1, renk=MAVI)
nokta(ax, 5, 0, renk=MAVI)
ax.text(4.0, 1.5, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
