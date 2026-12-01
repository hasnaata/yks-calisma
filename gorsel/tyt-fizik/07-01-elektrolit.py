import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.0, 3.4)
ax.axis("off"); ax.set_aspect("equal")
ax.add_patch(patches.Rectangle((0.5, 0.8), 6.0, 1.8, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
ax.text(3.5, 2.75, "İyonlu çözelti (tuzlu su)", ha="center", va="bottom", fontsize=12)
# kesit
ax.plot([3.5, 3.5], [0.65, 2.75 - 0.1], color=SOLUK, lw=1.4, ls="--")
ax.text(3.5, 0.55, "kesit", ha="center", va="top", color=SOLUK, fontsize=11)
for (x, y) in [(0.9, 2.2), (2.4, 1.15), (3.9, 2.15), (5.3, 1.2)]:
    ax.add_patch(patches.Circle((x, y), 0.2, facecolor=KIRMIZI, edgecolor=KIRMIZI))
    ax.text(x, y, "+", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax.annotate("", xy=(x + 0.75, y), xytext=(x + 0.22, y), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.5, mutation_scale=11))
for (x, y) in [(2.6, 2.15), (1.7, 1.45), (5.0, 1.7), (6.0, 2.2)]:
    ax.add_patch(patches.Circle((x, y), 0.2, facecolor=MAVI, edgecolor=MAVI))
    ax.text(x, y, "−", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax.annotate("", xy=(x - 0.75, y), xytext=(x - 0.22, y), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.5, mutation_scale=11))
ax.annotate("", xy=(5.5, 0.05), xytext=(1.5, 0.05), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2, mutation_scale=15))
ax.text(3.5, -0.15, "Akım  I  (pozitif iyonların yönünde)", ha="center", va="top", fontsize=11.5)
ax.set_xlim(0.2, 6.8); ax.set_ylim(-0.7, 3.2)
kaydet(fig, __file__)
