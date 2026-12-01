import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma 6: aynı doğrultudaki K (5 br, sağa), L (2 br, sağa), M (4 br, sola). Bileşke 3 br sağa (şekilde verilmez).
V = [((1, 3), (6, 3), "K", MAVI), ((3, 2), (5, 2), "L", YESIL), ((8, 1), (4, 1), "M", KIRMIZI)]
fig, ax = sekil(5, 2.6)
ax.set_aspect("equal")
for x in range(0, 10): ax.plot([x, x], [0, 4], color=CIZGI, lw=0.7, zorder=0)
for y in range(0, 5): ax.plot([0, 9], [y, y], color=CIZGI, lw=0.7, zorder=0)
for (p, q, ad, renk) in V:
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.4, mutation_scale=18))
    ax.text((p[0] + q[0]) / 2, p[1] + 0.12, ad, color=renk, fontsize=15, ha="center", va="bottom")
ax.text(9, -0.15, "1 kare = 1 br", ha="right", va="top", color=SOLUK, fontsize=11)
ax.set_xlim(-0.2, 9.2); ax.set_ylim(-0.7, 4.2); ax.axis("off")
kaydet(fig, __file__)
