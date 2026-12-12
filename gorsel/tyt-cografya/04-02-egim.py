import sys; sys.path.insert(0, "tools")
from cizim import *

# Eğim: yükselti farkı 400 m, yatay uzaklık 5.000 m → %8. Düşey eksen abartılmıştır.
fig, ax = sekil(6.0, 3.0)
ax.axis("off")
K, L, C = (0, 0), (10, 4), (10, 0)
ax.add_patch(plt.Polygon([K, L, C], closed=True, fc=YESIL_ACIK, ec="none"))
ax.plot([K[0], L[0]], [K[1], L[1]], color=YESIL, lw=3)
ax.plot([K[0], C[0]], [0, 0], color=YAZI, lw=1.6)
ax.plot([C[0], L[0]], [0, L[1]], color=YAZI, lw=1.6)
ax.plot([9.6, 9.6, 10], [0, 0.4, 0.4], color=YAZI, lw=1)
nokta(ax, *K); ax.text(-0.9, -0.35, "K (300 m)", ha="left", va="top", fontsize=12); nokta(ax, *L, "L (700 m)", dx=-2.6, dy=0.25)
ax.text(6.2, -0.35, "Yatay uzaklık: 5 km = 5.000 m", ha="center", va="top", fontsize=12)
ax.text(10.25, 2, "Yükselti\nfarkı:\n400 m", ha="left", va="center", fontsize=12, color=KIRMIZI)
ax.text(2.6, 3.2, "Eğim = 400 / 5.000 · 100 = %8", ha="center", va="center", fontsize=12, color=YESIL, weight="bold")
ax.set_xlim(-1.0, 12.6); ax.set_ylim(-1.0, 4.8)
kaydet(fig, __file__)
