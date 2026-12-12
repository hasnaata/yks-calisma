import sys; sys.path.insert(0, "tools")
from cizim import *

# 1950 sonrası Türk tiyatrosu zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.5, 2.4)
ax.set_xlim(1943, 1992); ax.set_ylim(-2.7, 1.0); ax.axis("off")
donemler = [(1950, 1960, CIZGI, SOLUK, "Dönüşüm"), (1960, 1970, MAVI, MAVI, "Altın çağ"),
            (1970, 1980, SARI, SARI, "Epik ve\npolitik"), (1980, 1990, KIRMIZI, KIRMIZI, "Durgunluk")]
for bas, son, renk, yrenk, ad in donemler:
    ax.add_patch(patches.Rectangle((bas, -0.12), son - bas, 0.24, color=renk, lw=0))
    ax.text((bas + son) / 2 + (1 if bas == 1950 else 0), 0.3 if bas != 1950 else -0.75, ad, ha="center", va="bottom", fontsize=10, color=yrenk, fontweight="bold")
ax.add_patch(patches.Rectangle((1944, -0.05), 6, 0.1, color=CIZGI, lw=0))
ust = [(1946, "çok partili hayat")]
for yil, ad in ust:
    ax.plot([yil, yil], [0, 0.45], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    ax.text(yil - 2.5, 0.5, str(yil) + "  " + ad, ha="left", va="bottom", fontsize=9.5, color=SOLUK)
olaylar = [(1949, "Devlet\nTiyatroları"), (1964, "Keşanlı Ali\nDestanı"),
           (1971, "muhtıra"), (1980, "askerî\nmüdahale")]
for yil, ad in olaylar:
    ax.plot([yil, yil], [0, -0.85], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    ax.text(yil, -0.9, str(yil), ha="center", va="top", fontsize=11, fontweight="bold")
    ax.text(yil, -1.4, ad, ha="center", va="top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
