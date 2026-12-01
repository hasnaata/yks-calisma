import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: özdeş üç şişe; K boş, L yarıya kadar, M dörtte üçüne kadar su dolu.
fig, ax = sekil(5.6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
def sise(x0, doluluk, ad):
    # gövde 0..4 yükseklik, genişlik 2; boyun 4..5.2, genişlik 0.8
    if doluluk > 0:
        ax.add_patch(patches.Rectangle((x0 + 0.05, 0.05), 1.9, 4 * doluluk - 0.05, facecolor=MAVI_ACIK, edgecolor="none"))
        ax.plot([x0 + 0.05, x0 + 1.95], [4 * doluluk, 4 * doluluk], color=MAVI, lw=1.4)
    xs = [x0 + 0.6, x0 + 0.6, x0, x0, x0 + 2, x0 + 2, x0 + 1.4, x0 + 1.4]
    ys = [5.2, 4.4, 3.8, 0, 0, 3.8, 4.4, 5.2]
    ax.plot(xs, ys, color=YAZI, lw=1.8)
    ax.text(x0 + 1, -0.55, ad, ha="center", va="top", fontsize=14)
sise(0, 0, "K"); sise(3, 0.5, "L"); sise(6, 0.75, "M")
ax.set_xlim(-0.3, 8.3); ax.set_ylim(-1.3, 5.5)
kaydet(fig, __file__)
