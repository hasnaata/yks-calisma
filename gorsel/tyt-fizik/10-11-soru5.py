import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 5 düzeneği: beyaz ışık -> cyan filtre -> sarı filtre -> perde (geçen ışığın rengi gösterilmez).
S, C = "#f5c400", "#22d3ee"
fig, ax = sekil(6.2, 2.4)
ax.add_patch(patches.Circle((0.4, 1.2), 0.38, fc="#fff6c8", ec=SOLUK, lw=1.4))
ax.text(0.4, 0.55, "beyaz\nışık", ha="center", va="top", fontsize=11)
for x0, x1 in ((0.8, 3.0), (3.3, 5.6), (5.9, 8.0)):
    ax.plot([x0, x1], [1.2, 1.2], color=SOLUK, lw=2, ls=(0, (5, 3)))
    ax.annotate("", xy=((x0 + x1) / 2 + 0.15, 1.2), xytext=((x0 + x1) / 2 - 0.15, 1.2),
                arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2, mutation_scale=12))
for x, renk, ad in ((3.0, C, "cyan\nfiltre"), (5.6, S, "sarı\nfiltre")):
    ax.add_patch(patches.Rectangle((x, 0.35), 0.3, 1.7, fc=renk, ec=SOLUK, lw=1, alpha=0.85))
    ax.text(x + 0.15, 0.25, ad, ha="center", va="top", fontsize=11)
ax.add_patch(patches.Rectangle((8.0, 0.2), 0.18, 2.0, fc="white", ec=SOLUK, lw=1.2))
ax.text(8.1, 0.1, "perde", ha="center", va="top", fontsize=11)
ax.text(8.55, 1.2, "?", ha="center", va="center", fontsize=16, fontweight="bold")
ax.set_xlim(-0.1, 8.8); ax.set_ylim(-0.75, 2.3); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
