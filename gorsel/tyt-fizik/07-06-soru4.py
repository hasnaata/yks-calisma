import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 4: sayfa düzleminde düşey tel, akım yukarı; K solda, L sağda
fig, ax = sekil(4.2, 3.8); ax.axis("off"); ax.set_aspect("equal")
ax.plot([0, 0], [-2, 2], color=YAZI, lw=3, solid_capstyle="round")
ax.annotate("", xy=(0, 0.9), xytext=(0, -0.3), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2.5, mutation_scale=22))
ax.text(0.3, 0.25, "i", fontsize=15, style="italic")
nokta(ax, -1.6, -0.2, ""); ax.text(-1.6, 0.15, "K", ha="center", fontsize=14)
nokta(ax, 1.6, -0.2, ""); ax.text(1.6, 0.15, "L", ha="center", fontsize=14)
for x0, x1 in ((-1.55, -0.05), (0.05, 1.55)):
    ax.annotate("", xy=(x1, -0.75), xytext=(x0, -0.75), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
    ax.text((x0 + x1) / 2, -1.15, "d", ha="center", fontsize=13, color=SOLUK)
ax.text(0, -2.45, "sayfa düzlemi", ha="center", fontsize=11.5, color=SOLUK)
ax.set_xlim(-2.3, 2.3); ax.set_ylim(-2.7, 2.2)
kaydet(fig, __file__)
