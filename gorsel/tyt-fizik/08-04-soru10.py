import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 10: yatay sulama borusu; K, L, M, N, R noktalarında kesitler farklı (en dar M).
fig, ax = sekil(6.4, 3.0); ax.set_aspect("equal"); ax.axis("off")
bol = [(0.0, 1.2, 0.55, "K"), (1.6, 2.6, 0.38, "L"), (3.0, 4.0, 0.2, "M"), (4.4, 5.4, 0.7, "N"), (5.8, 7.0, 0.45, "R")]
xs, ys = [], []
for a, b, r, ad in bol:
    xs += [a, b]; ys += [r, r]
ys_alt = [-y for y in ys]
ax.fill_between(xs, ys_alt, ys, color=MAVI_ACIK, lw=0)
ax.plot(xs, ys, color=YAZI, lw=2); ax.plot(xs, ys_alt, color=YAZI, lw=2)
for a, b, r, ad in bol:
    m = (a + b) / 2
    ax.plot([m, m], [-r, -r - 0.25], color=SOLUK, lw=1.2)
    ax.text(m, -r - 0.3, ad, ha="center", va="top", fontsize=13, fontweight="bold")
ax.annotate("", xy=(0.9, 0.0), xytext=(0.15, 0.0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
ax.text(0.15, 0.62, "su", fontsize=11, color=KIRMIZI)
# depo
ax.add_patch(patches.Rectangle((4.9, -2.6), 2.2, 0.9, facecolor=YESIL_ACIK, edgecolor=YAZI, lw=1.6))
ax.text(6.0, -2.15, "sıvı gübre", ha="center", va="center", fontsize=11, color=YESIL)
ax.set_xlim(-0.2, 7.2); ax.set_ylim(-2.8, 1.0)
kaydet(fig, __file__)
