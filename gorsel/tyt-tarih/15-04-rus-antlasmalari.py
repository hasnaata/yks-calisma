import sys; sys.path.insert(0, "tools")
from cizim import *

# Osmanlı-Rus savaşlarını bitiren antlaşmalar (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 3.6)
ax.set_xlim(1762, 1890); ax.set_ylim(-3.1, 2.9); ax.axis("off")
ax.add_patch(patches.Rectangle((1774, -0.12), 1878 - 1774, 0.24, color=CIZGI, lw=0))
olaylar = [(1774, "Küçük\nKaynarca", 1, "center"), (1779, "Aynalıkavak", -1, "left"),
           (1792, "Yaş", 1, "center"), (1812, "Bükreş", -1, "center"),
           (1829, "Edirne", 1, "center"), (1833, "Hünkâr\nİskelesi", -1, "left"),
           (1856, "Paris", 1, "center"), (1878, "Ayastefanos\nBerlin", -1, "center")]
for yil, ad, yon, ha in olaylar:
    renk = MAVI if yil == 1833 else KIRMIZI
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=7, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha=ha, va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
ax.plot(1772, -2.75, "o", color=KIRMIZI, markersize=7, markeredgecolor="white")
ax.text(1774, -2.75, "savaşla ilgili antlaşma", va="center", fontsize=10, color=KIRMIZI)
ax.plot(1830, -2.75, "o", color=MAVI, markersize=7, markeredgecolor="white")
ax.text(1832, -2.75, "ittifak antlaşması", va="center", fontsize=10, color=MAVI)
kaydet(fig, __file__)
