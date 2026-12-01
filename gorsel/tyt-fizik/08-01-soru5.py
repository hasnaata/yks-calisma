import sys; sys.path.insert(0, "tools")
from cizim import *

# Özdeş tuğlalar (a x a x 2a), yatay zeminde üç düzenek. Eğik izdüşüm.
K = 0.5 * np.cos(np.radians(40)), 0.5 * np.sin(np.radians(40))

def kutu(ax, x, y, w, d, h):
    dx, dy = d * K[0], d * K[1]
    on = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    ust = [(x, y + h), (x + w, y + h), (x + w + dx, y + h + dy), (x + dx, y + h + dy)]
    yan = [(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)]
    for p, r in ((on, "#c98a6b"), (ust, "#e4b59c"), (yan, "#a96a4f")):
        ax.add_patch(patches.Polygon(p, closed=True, facecolor=r, edgecolor=YAZI, lw=1.2))

fig, ax = sekil(6.0, 3.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-0.5, -0.3), 13.5, 0.3, facecolor="#e6e1d6", edgecolor="none"))
kutu(ax, 0.5, 0, 1, 1, 2)                       # I: tek tuğla dik
kutu(ax, 3.2, 0, 2, 1, 1); kutu(ax, 3.2, 1, 2, 1, 1)    # II: iki tuğla üst üste yatık
kutu(ax, 7.6, 0, 2, 1, 1); kutu(ax, 9.6, 0, 2, 1, 1); kutu(ax, 8.6, 1, 2, 1, 1)  # III
for x, ad in ((1.0, "I"), (4.2, "II"), (9.6, "III")):
    ax.text(x, -0.6, ad, ha="center", va="top", fontsize=14, fontweight="bold")
ax.set_xlim(-0.5, 13); ax.set_ylim(-1.5, 3.0)
kaydet(fig, __file__)
