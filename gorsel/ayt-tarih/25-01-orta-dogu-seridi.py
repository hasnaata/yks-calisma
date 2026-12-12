import sys; sys.path.insert(0, "tools")
from cizim import *

# Orta Doğu'da savaşlar ve antlaşmalar (ölçekli: yıllar gerçek aralıklarla)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(1944.5, 1991.5); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.plot([1948, 1988], [0, 0], color=CIZGI, lw=4, solid_capstyle="butt")
ax.add_patch(patches.Rectangle((1980, -0.16), 8, 0.32, color=SARI, lw=0, zorder=3))
olaylar = [(1948, "1948", "Arap-İsrail\nSavaşı", 1, KIRMIZI), (1956, "1956", "Süveyş\nKrizi", -1, KIRMIZI),
           (1967, "1967", "Altı Gün\nSavaşı", 1, KIRMIZI), (1973, "1973", "Yom Kippur\nSavaşı", -1, KIRMIZI),
           (1978, "1978", "Camp David", 1, YESIL), (1984, "1980-88", "Irak-İran\nSavaşı", -1, SARI)]
for x, yil, ad, yon, renk in olaylar:
    ax.plot([x, x], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(x, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=4)
    y = 1.0 * yon
    ax.text(x, y, yil, ha="center", va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(x, y + 0.45 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
