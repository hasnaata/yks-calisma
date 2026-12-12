import sys; sys.path.insert(0, "tools")
from cizim import *

# Tanzimat'tan Millî Edebiyat'a tiyatro: ölçekli zaman şeridi (yıllar gerçek aralıklarla)
fig, ax = sekil(6.5, 2.4)
ax.set_xlim(1852, 1926); ax.set_ylim(-2.9, 0.9); ax.axis("off")
donemler = [(1860, 1876, MAVI, "Tanzimat I"), (1876, 1896, SARI, "Tanzimat II"),
            (1896, 1901, KIRMIZI, "Servetifünun"), (1911, 1923, YESIL, "Millî Edebiyat")]
for bas, son, renk, ad in donemler:
    ax.add_patch(patches.Rectangle((bas, -0.12), son - bas, 0.24, color=renk, lw=0))
    x = {"Tanzimat II": 1884, "Servetifünun": 1902}.get(ad, (bas + son) / 2)
    ax.text(x, 0.3, ad, ha="center", va="bottom", fontsize=9.5, color=renk)
olaylar = [(1860, "Şair Evlenmesi\nyayımlanır", -2), (1873, "Vatan yahut\nSilistre sahnede", 3),
           (1914, "Darülbedayi\nkurulur", 0)]
for yil, ad, kay in olaylar:
    ax.plot([yil, yil], [0, -0.95], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    ax.text(yil, -1.0, str(yil), ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(yil + kay, -1.45, ad, ha="center", va="top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
