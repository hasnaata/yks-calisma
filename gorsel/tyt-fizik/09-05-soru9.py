import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 9: üstten görünüm, kareli zemin. Dalga boyları K: 2, L: 1, M: 3 kare. Dalgalar sınırlara dik geçiyor.
fig, ax = sekil(6.0, 2.6); ax.set_aspect("equal"); ax.axis("off")
for x0, x1 in ((0, 6), (6, 9), (9, 15)): ax.add_patch(patches.Rectangle((x0, 0), x1 - x0, 5, color=MAVI_ACIK, zorder=0))
for i in range(16): ax.plot([i, i], [0, 5], color=CIZGI, lw=0.7, zorder=1)
for j in range(6): ax.plot([0, 15], [j, j], color=CIZGI, lw=0.7, zorder=1)
for xb in (6, 9): ax.plot([xb, xb], [0, 5], color=YAZI, lw=1.4, ls="--", zorder=2)
for xs in (1, 3, 5, 6.5, 7.5, 8.5, 10.5, 13.5): ax.plot([xs, xs], [0.3, 4.7], color=MAVI, lw=2.6, zorder=3)
ax.add_patch(patches.Rectangle((-0.45, 0.3), 0.3, 4.4, color=SARI, zorder=3))
ax.annotate("", xy=(2.8, 2.5), xytext=(1.2, 2.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8), zorder=4)
for x, ad in ((3, "K"), (7.5, "L"), (12, "M")): ax.text(x, -0.4, ad, ha="center", va="top", fontsize=14, fontweight="bold")
ax.set_xlim(-0.6, 15.1); ax.set_ylim(-1.3, 5.1)
kaydet(fig, __file__)
