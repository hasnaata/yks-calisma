import sys; sys.path.insert(0, "tools")
from cizim import *

# Büyük Selçuklu Devleti zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 3.0)
ax.set_xlim(1030, 1167); ax.set_ylim(-2.6, 2.4); ax.axis("off")
ax.add_patch(patches.Rectangle((1040, -0.12), 1092 - 1040, 0.24, color=YESIL, lw=0))
ax.add_patch(patches.Rectangle((1092, -0.12), 1157 - 1092, 0.24, color=KIRMIZI, lw=0))
ax.text(1055.5, 0.35, "yükseliş", ha="center", va="bottom", fontsize=10, color=YESIL)
ax.text(1115, 0.35, "taht kavgaları", ha="center", va="bottom", fontsize=10, color=KIRMIZI)
olaylar = [(1040, "Dandanakan\nkuruluş", 1), (1055, "Bağdat\nSeferi", -1), (1071, "Malazgirt", 1),
           (1092, "Melikşah\nölür", -1), (1141, "Katvan\nyenilgisi", 1), (1157, "Sencer\nölür", -1)]
for yil, ad, yon in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha="center", va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
