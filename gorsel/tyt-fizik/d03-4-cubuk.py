import sys; sys.path.insert(0, "tools")
from cizim import *
fig, ax = sekil(6, 2.8); ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(patches.Rectangle((-6, 1.5), 6, 0.35, facecolor="#e7b48a", edgecolor=SARI, lw=1.5))
ax.add_patch(patches.Rectangle((0, 1.5), 6, 0.35, facecolor="#c9ccd2", edgecolor=SOLUK, lw=1.5))
ax.text(-3, 2.2, "Bakır", ha="center", fontsize=13, color=SARI)
ax.text(3, 2.2, "Demir", ha="center", fontsize=13, color=SOLUK)
# alev
ax.add_patch(patches.Polygon([(-0.35, 0.35), (0.35, 0.35), (0, 1.35)], closed=True, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.5))
ax.plot([-0.5, 0.5], [0.3, 0.3], color=YAZI, lw=3)
# mum damlası yerleri: ek yerinden 1, 2, 3, 4, 5 birim uzakta
for i in range(1, 6):
    for s, dusen in ((-1, 4), (1, 2)):
        x = s * i
        if i <= dusen:
            ax.plot(x, 1.32, "o", markersize=9, markerfacecolor="white", markeredgecolor=SOLUK, markeredgewidth=1.3)
        else:
            ax.plot(x, 1.32, "o", markersize=9, color=SARI)
ax.plot(-4.2, 0.45, "o", markersize=9, color=SARI); ax.text(-3.9, 0.45, "duran damla", va="center", fontsize=11)
ax.plot(1.6, 0.45, "o", markersize=9, markerfacecolor="white", markeredgecolor=SOLUK, markeredgewidth=1.3); ax.text(1.9, 0.45, "düşmüş damla", va="center", fontsize=11)
ax.set_xlim(-6.3, 6.3); ax.set_ylim(0.1, 2.6)
kaydet(fig, __file__)
