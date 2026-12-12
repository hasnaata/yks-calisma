import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 20: (−4, 1) dolu → (−2, 3) boş; (−2, −1) dolu → (1, 2) boş; (1, 2) boş → (3, 0) boş, f(1) = 4;
# (3, 2) dolu → (4, 1) dolu. Limitin olmadığı noktalar −2 ve 3 (toplam 1); x = 1'de limit 2'dir.
fig, ax = sekil(6, 4.2)
eksenler(ax, x=(-4.8, 4.8), y=(-1.8, 4.8)); ax.set_aspect("equal")
xs = [-4, -3, -2, -1, 1, 2, 3, 4]; ys = [-1, 1, 2, 3, 4]
ax.set_xticks(xs); ax.set_xticklabels([str(v).replace("-", "−") for v in xs])
ax.set_yticks(ys); ax.set_yticklabels([str(v).replace("-", "−") for v in ys])
for P, Q in (((-4, 1), (-2, 3)), ((-2, -1), (1, 2)), ((1, 2), (3, 0)), ((3, 2), (4, 1))):
    ax.plot(*zip(P, Q), color=MAVI)
nokta(ax, -4, 1, renk=MAVI); nokta(ax, -2, 3, renk=MAVI, dolu=False); nokta(ax, -2, -1, renk=MAVI)
nokta(ax, 1, 2, renk=MAVI, dolu=False); nokta(ax, 1, 4, renk=MAVI); nokta(ax, 3, 0, renk=MAVI, dolu=False)
nokta(ax, 3, 2, renk=MAVI); nokta(ax, 4, 1, renk=MAVI)
ax.text(3.6, 2.2, "f", color=MAVI, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
