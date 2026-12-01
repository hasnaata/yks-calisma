import sys; sys.path.insert(0, "tools")
from cizim import *

# Monomerler ayrı ayrı -> uç uca bağlanınca polimer zinciri
fig, ax = sekil(6.2, 3.4)
ax.set_xlim(0, 12.4); ax.set_ylim(0, 6.8); ax.axis("off"); ax.set_aspect("equal")
r = 0.38
# ayrı monomerler (sol)
for (x, y) in [(0.8, 4.6), (2.0, 5.3), (1.6, 3.6), (2.9, 4.2), (0.9, 2.9), (2.6, 2.7)]:
    ax.add_patch(patches.Circle((x, y), r, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
ax.text(1.85, 1.5, "Monomerler", ha="center", fontsize=13, fontweight="bold", color=MAVI)
ax.text(1.85, 0.85, "(küçük birimler)", ha="center", fontsize=11, color=SOLUK)
# ok
ax.annotate("", xy=(5.4, 4.0), xytext=(3.8, 4.0), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2))
ax.text(4.6, 4.45, "bağlanma", ha="center", fontsize=11, color=SOLUK)
# zincir (sağ)
xs = np.linspace(6.0, 11.8, 9); ys = 4.0 + 0.45 * np.sin(np.linspace(0, 2 * np.pi, 9))
ax.plot(xs, ys, color=YESIL, lw=2.5, zorder=1)
for x, y in zip(xs, ys):
    ax.add_patch(patches.Circle((x, y), r, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.8, zorder=2))
ax.text(8.9, 1.5, "Polimer", ha="center", fontsize=13, fontweight="bold", color=YESIL)
ax.text(8.9, 0.85, "(uzun zincir)", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
