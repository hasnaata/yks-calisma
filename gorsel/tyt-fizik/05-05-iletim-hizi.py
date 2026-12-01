import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.patches import Polygon, FancyArrowPatch

# Bir levhadan iletimle ısı geçişi: sıcak yüz T1, soğuk yüz T2, yüzey alanı A, kalınlık Δx.
fig, ax = sekil(6.0, 3.6)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-0.5, 10.5); ax.set_ylim(-1.3, 5.4)
x1, x2, dx, dy = 3.5, 5.5, 1.2, 0.9   # ön yüz x1..x2, derinlik kayması
on = [(x1, 0), (x2, 0), (x2, 4), (x1, 4)]
ax.add_patch(Polygon([(x1, 0), (x1 + dx, dy), (x1 + dx, 4 + dy), (x1, 4)], facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.5))
ax.add_patch(Polygon([(x1, 4), (x2, 4), (x2 + dx, 4 + dy), (x1 + dx, 4 + dy)], facecolor="#ece8df", edgecolor=SOLUK, lw=1.2))
ax.add_patch(Polygon([(x2, 0), (x2 + dx, dy), (x2 + dx, 4 + dy), (x2, 4)], facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.5))
ax.add_patch(Polygon(on, facecolor="#f4f1ea", edgecolor=SOLUK, lw=1.5))
ax.text(x1 + dx / 2 - 2.0, 2.6, "Sıcak yüz", color=KIRMIZI, ha="center", fontsize=12)
ax.text(x1 + dx / 2 - 2.0, 2.05, "$T_1$", color=KIRMIZI, ha="center", fontsize=15)
ax.text(x2 + dx + 1.7, 2.6, "Soğuk yüz", color=MAVI, ha="center", fontsize=12)
ax.text(x2 + dx + 1.7, 2.05, "$T_2$", color=MAVI, ha="center", fontsize=15)
ax.add_patch(FancyArrowPatch((0.2, 1.2), (10.2, 1.2), arrowstyle="-|>", mutation_scale=20, color=KIRMIZI, lw=2.5, zorder=0))
ax.text(9.6, 0.55, "ısı", color=KIRMIZI, ha="center", fontsize=12)
ax.text(x2 + dx / 2, 3.3, "$A$", color=MAVI, ha="center", fontsize=15)
ax.annotate("", xy=(x2, -0.6), xytext=(x1, -0.6), arrowprops=dict(arrowstyle="<->", color=YAZI, lw=1.4))
ax.text((x1 + x2) / 2, -1.25, "kalınlık $\\Delta x$", ha="center", fontsize=12)
kaydet(fig, __file__)
