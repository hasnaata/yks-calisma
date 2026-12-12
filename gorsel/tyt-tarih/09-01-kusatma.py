import sys; sys.path.insert(0, "tools")
from cizim import *

# İstanbul kuşatmasının önemli günleri (1453). Ölçekli değil: olaylar eşit aralıklı dizilir.
olaylar = [(0, "6 Nisan", "Kuşatma\nbaşlar", MAVI),
           (1, "18 Nisan", "Kara\nsaldırısı\nbaşarısız", KIRMIZI),
           (2, "20 Nisan", "Deniz\nsaldırısı\nbaşarısız", KIRMIZI),
           (3, "22 Nisan", "Gemiler\nkaradan\nHaliç'e", YESIL),
           (4.95, "29 Mayıs", "Fetih", MAVI)]
fig, ax = sekil(6.4, 2.6)
ax.set_xlim(-0.5, 5.45); ax.set_ylim(-2.3, 1.0); ax.axis("off")
ax.annotate("", xy=(5.4, 0), xytext=(-0.45, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
ax.plot([3.45, 4.6], [0, 0], color="white", lw=4, zorder=2)
ax.plot([3.45, 4.6], [0, 0], color=SOLUK, lw=1.4, ls=(0, (2, 3)), zorder=2)
ax.text(4.03, -0.3, "5 haftadan\nuzun", ha="center", va="top", fontsize=10, color=SOLUK)
for x, gun, olay, renk in olaylar:
    ax.plot([x], [0], "o", color=renk, ms=10, zorder=3)
    ax.text(x, 0.35, gun, ha="center", va="bottom", fontsize=11, fontweight="bold", color=renk)
    ax.text(x, -0.3, olay, ha="center", va="top", fontsize=10, color=YAZI)
kaydet(fig, __file__)
