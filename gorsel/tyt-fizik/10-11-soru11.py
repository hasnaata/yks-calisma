import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: beyaz ışık magenta filtreden geçip beyaz ışıkta sarı görünen karta düşer; göz kartı X filtresinin arkasından görür.
S, MG = "#f5c400", "#e021d0"
fig, ax = sekil(6.0, 3.2)
ax.add_patch(patches.Circle((0.4, 2.6), 0.36, fc="#fff6c8", ec=SOLUK, lw=1.4))
ax.text(0.4, 3.1, "beyaz ışık", ha="center", va="bottom", fontsize=11)
ax.add_patch(patches.Rectangle((1.55, 2.0), 0.28, 1.25, fc=MG, ec=SOLUK, lw=1, alpha=0.85))
ax.text(1.69, 3.35, "magenta\nfiltre", ha="center", va="bottom", fontsize=11)
ax.add_patch(patches.Rectangle((2.6, 0), 3.4, 0.35, fc=S, ec=SOLUK, lw=1.2))
ax.text(4.3, -0.15, "kart (beyaz ışıkta sarı)", ha="center", va="top", fontsize=11)
def ok(x0, y0, x1, y1):
    ax.plot([x0, x1], [y0, y1], color=SOLUK, lw=2, ls=(0, (5, 3)))
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2; dx, dy = (x1 - x0) * 0.1, (y1 - y0) * 0.1
    ax.annotate("", xy=(xm + dx, ym + dy), xytext=(xm - dx, ym - dy), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2, mutation_scale=12))
ok(0.78, 2.6, 1.55, 2.6); ok(1.83, 2.6, 4.15, 0.35); ok(4.15, 0.35, 6.1, 2.6); ax.plot([6.38, 6.68], [2.6, 2.6], color=SOLUK, lw=2, ls=(0, (3, 2)))
ax.add_patch(patches.Rectangle((6.1, 1.95), 0.28, 1.25, fc="white", ec=YAZI, lw=1.4, hatch="//"))
ax.text(6.24, 3.3, "X filtresi", ha="center", va="bottom", fontsize=11)
ax.add_patch(patches.Ellipse((7.0, 2.6), 0.6, 0.34, fc="white", ec=YAZI, lw=1.4))
ax.add_patch(patches.Circle((6.9, 2.6), 0.11, fc=YAZI))
ax.text(7.0, 2.25, "göz", ha="center", va="top", fontsize=11)
ax.set_xlim(-0.1, 7.5); ax.set_ylim(-0.8, 4.2); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
