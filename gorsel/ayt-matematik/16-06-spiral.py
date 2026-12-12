import sys; sys.path.insert(0, "tools")
from cizim import *

# Kenarları 1, 1, 2, 3, 5, 8 olan kareler ve içlerinden geçen çeyrek çember yayları.
fig, ax = sekil(5.6, 4.0)
ax.axis("off"); ax.set_aspect("equal")
F = [1, 1, 2, 3, 5, 8]
# Karelerin sol alt köşeleri ve yay merkezleri / açıları (saat yönünün tersine büyüyen düzen)
kareler = [((0, 0), 1), ((-1, 0), 1), ((-1, -2), 2), ((1, -2), 3), ((-1, 1), 5), ((-9, -2), 8)]
yaylar = [((0, 0), 1, 0, 90), ((0, 0), 1, 90, 180), ((1, 0), 2, 180, 270), ((1, 1), 3, 270, 360),
          ((-1, 1), 5, 0, 90), ((-1, -2), 8, 90, 180)]
renk = [MAVI_ACIK, YESIL_ACIK, SARI_ACIK, KIRMIZI_ACIK, MAVI_ACIK, YESIL_ACIK]
for ((x, y), s), r in zip(kareler, renk):
    ax.add_patch(patches.Rectangle((x, y), s, s, facecolor=r, edgecolor=SOLUK, lw=1.3))
    ax.text(x + s / 2, y + s / 2, str(s), ha="center", va="center", fontsize=9 + 2 * min(s, 5) ** 0.6, color=YAZI)
for (c, rr, t1, t2) in yaylar:
    ax.add_patch(patches.Arc(c, 2 * rr, 2 * rr, theta1=t1, theta2=t2, color=KIRMIZI, lw=2.2))
ax.set_xlim(-9.2, 4.2); ax.set_ylim(-2.2, 6.2)
kaydet(fig, __file__)
