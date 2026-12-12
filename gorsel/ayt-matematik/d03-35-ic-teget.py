import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 35: A'da dik üçgen, |AB| = 6, |AC| = 8, |BC| = 10; iç teğet çember r = 2, merkez (2, 2).
# Çember hipotenüse T'de değer: |BT| = 4, |TC| = 6. Dik kenar uzunlukları yazılmaz (sorulan onlara bağlı).
fig, ax = sekil(4.6, 5.2); ax.set_aspect("equal"); ax.axis("off")
A, B, C, T = (0, 0), (6, 0), (0, 8), (3.6, 3.2)
ax.add_patch(patches.Polygon([A, B, C], closed=True, fill=False, edgecolor=YAZI, lw=2))
ax.add_patch(patches.Circle((2, 2), 2, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.plot([0, 0.5, 0.5], [0.5, 0.5, 0], color=SOLUK, lw=1)
nokta(ax, *T)
ax.text(-0.25, -0.25, "A", ha="right", va="top"); ax.text(6.25, -0.25, "B", ha="left", va="top"); ax.text(-0.25, 8.2, "C", ha="right", va="bottom")
ax.text(T[0] + 0.3, T[1] + 0.25, "T", ha="left", va="bottom")
ax.text(5.15, 1.75, "4", ha="left", va="bottom", color=KIRMIZI); ax.text(2.15, 5.75, "6", ha="left", va="bottom", color=KIRMIZI)
ax.set_xlim(-1, 7.2); ax.set_ylim(-1, 9)
kaydet(fig, __file__)
