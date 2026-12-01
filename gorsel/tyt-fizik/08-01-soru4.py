import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı tuğla (20 cm x 10 cm x 4 cm) üç konumda. I: dik (10x4), II: yatık (20x10), III: yan (20x4). Ölçekli.
K = 0.5 * np.cos(np.radians(40)), 0.5 * np.sin(np.radians(40))

def kutu(ax, x, w, d, h, a, b, c):
    dx, dy = d * K[0], d * K[1]
    on = [(x, 0), (x + w, 0), (x + w, h), (x, h)]
    ust = [(x, h), (x + w, h), (x + w + dx, h + dy), (x + dx, h + dy)]
    yan = [(x + w, 0), (x + w + dx, dy), (x + w + dx, h + dy), (x + w, h)]
    for p, r in ((on, "#c98a6b"), (ust, "#e4b59c"), (yan, "#a96a4f")):
        ax.add_patch(patches.Polygon(p, closed=True, facecolor=r, edgecolor=YAZI, lw=1.2))
    ax.text(x + w / 2, -1.6, a, ha="center", va="top", fontsize=12)
    ax.text(x - 0.6, h / 2, b, ha="right", va="center", fontsize=12)
    ax.text(x + w + dx / 2 + 1.5, h + dy / 2 + 0.5, c, ha="left", va="center", fontsize=12)

fig, ax = sekil(6.2, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((-2, -1.0), 82, 1.0, facecolor="#e6e1d6", edgecolor="none"))
kutu(ax, 2, 10, 4, 20, "10", "20", "4")
kutu(ax, 21, 20, 10, 4, "20", "4", "10")
kutu(ax, 55, 20, 4, 10, "20", "10", "4")
for x, ad in ((7, "I"), (31, "II"), (65, "III")):
    ax.text(x, -4.6, ad, ha="center", va="top", fontsize=14, fontweight="bold")
ax.set_xlim(-3, 80); ax.set_ylim(-7.5, 23)
kaydet(fig, __file__)
