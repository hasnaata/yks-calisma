import sys; sys.path.insert(0, "tools")
from cizim import *

# 1990 sonrası Türkiye zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi; etiketler gerektiğinde yana kaydırıldı)
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(1990, 2022); ax.set_ylim(-2.9, 2.6); ax.axis("off")
ax.add_patch(patches.Rectangle((1994, -0.12), 2016 - 1994, 0.24, color=CIZGI, lw=0))
# (yıl, etiket, yön, renk, etiketin yatay kayması)
olaylar = [(1994, "ekonomik\nkriz", 1, SARI, 0), (1997, "28 Şubat", -1, KIRMIZI, 0),
           (2001, "ekonomik\nkriz", 1, SARI, 0), (2007, "e-muhtıra", -1, KIRMIZI, 0),
           (2008, "küresel\nkriz", 1, SARI, 0), (2013, "17/25\nAralık", -1, KIRMIZI, -0.6),
           (2015, "Aziz Sancar\nNobel", 1, YESIL, 0), (2016, "15 Temmuz", -1, KIRMIZI, 1.6)]
for yil, ad, yon, renk, kay in olaylar:
    tx = yil + kay
    ax.plot([yil, tx], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=6, markeredgecolor="white", zorder=5)
    y = 1.0 * yon
    ax.text(tx, y, str(yil), ha="center", va="bottom" if yon > 0 else "top", fontsize=11, fontweight="bold", color=renk)
    ax.text(tx, y + 0.45 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
