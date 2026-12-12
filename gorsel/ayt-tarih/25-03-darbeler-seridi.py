import sys; sys.path.insert(0, "tools")
from cizim import *

# 1960-1990 iç siyaset zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi; etiketler gerektiğinde yana kaydırıldı)
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(1957, 1988); ax.set_ylim(-2.9, 2.6); ax.axis("off")
ax.add_patch(patches.Rectangle((1960, -0.12), 1983 - 1960, 0.24, color=CIZGI, lw=0))
# (yıl, etiket, yön, renk, etiketin yatay kayması)
olaylar = [(1960, "27 Mayıs\ndarbesi", 1, KIRMIZI, 0), (1961, "1961\nAnayasası", -1, MAVI, 0.6),
           (1971, "12 Mart\nmuhtırası", 1, KIRMIZI, 0), (1980, "12 Eylül\ndarbesi", 1, KIRMIZI, -1.2),
           (1982, "1982\nAnayasası", -1, MAVI, 0), (1983, "seçim,\nÖzal", 1, YESIL, 1.6)]
for yil, ad, yon, renk, kay in olaylar:
    tx = yil + kay
    ax.plot([yil, tx], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=6, markeredgecolor="white", zorder=5)
    y = 1.0 * yon
    ax.text(tx, y, str(yil), ha="center", va="bottom" if yon > 0 else "top", fontsize=11, fontweight="bold", color=renk)
    ax.text(tx, y + 0.45 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
