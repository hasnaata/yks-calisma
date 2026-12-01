import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 5: üstten görünüm, kareli zemin (1 kare = 1 cm). K'de dalga boyu 2, L'de 3 kare. Dalgalar sınıra dik geçiyor.
fig, ax = sekil(6.0, 2.6); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Rectangle((0, 0), 6, 5, color=MAVI_ACIK, zorder=0))
ax.add_patch(patches.Rectangle((6, 0), 9, 5, color=MAVI_ACIK, zorder=0))
for i in range(16): ax.plot([i, i], [0, 5], color=CIZGI, lw=0.7, zorder=1)
for j in range(6): ax.plot([0, 15], [j, j], color=CIZGI, lw=0.7, zorder=1)
ax.plot([6, 6], [0, 5], color=YAZI, lw=1.4, ls="--", zorder=2)
for xs in (1, 3, 5, 7.5, 10.5, 13.5): ax.plot([xs, xs], [0.3, 4.7], color=MAVI, lw=2.6, zorder=3)
ax.add_patch(patches.Rectangle((-0.45, 0.3), 0.3, 4.4, color=SARI, zorder=3))
ax.annotate("", xy=(2.8, 2.5), xytext=(1.2, 2.5), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8), zorder=4)
ax.text(3, -0.4, "K", ha="center", va="top", fontsize=14, fontweight="bold")
ax.text(10.5, -0.4, "L", ha="center", va="top", fontsize=14, fontweight="bold")
ax.set_xlim(-0.6, 15.1); ax.set_ylim(-1.3, 5.1)
kaydet(fig, __file__)
