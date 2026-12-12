import sys; sys.path.insert(0, "tools")
from cizim import *

# Her adımda her dolu üçgen 4 eş üçgene bölünür, ortadaki boşaltılır: 1, 3, 9 dolu üçgen.
fig, ax = sekil(6, 2.3)
ax.axis("off"); ax.set_aspect("equal")
h = np.sqrt(3) / 2
def ucgen(x, y, a, adim):
    if adim == 1:
        ax.add_patch(patches.Polygon([(x, y), (x + a, y), (x + a / 2, y + a * h)], closed=True, facecolor=MAVI, edgecolor=MAVI, lw=0.8))
        return
    b = a / 2
    ucgen(x, y, b, adim - 1); ucgen(x + b, y, b, adim - 1); ucgen(x + b / 2, y + b * h, b, adim - 1)
for k in range(3):
    x0 = 2.4 * k
    ax.add_patch(patches.Polygon([(x0, 0), (x0 + 2, 0), (x0 + 1, 2 * h)], closed=True, facecolor="white", edgecolor=SOLUK, lw=1))
    ucgen(x0, 0, 2, k + 1)
    ax.text(x0 + 1, -0.25, f"{k + 1}. adım", ha="center", va="top", fontsize=12, color=YAZI)
ax.set_xlim(-0.2, 7.0); ax.set_ylim(-0.75, 2 * h + 0.1)
kaydet(fig, __file__)
