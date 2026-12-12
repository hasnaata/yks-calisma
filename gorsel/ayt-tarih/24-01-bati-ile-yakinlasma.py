import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'nin Batı Bloku ile yakınlaşması (ölçekli: yıllar gerçek aralıklarla)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(1946.2, 1956.0); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.add_patch(patches.Rectangle((1947, -0.12), 1955 - 1947, 0.24, color=MAVI, lw=0))
olaylar = [(1947, "1947", "Truman\nDoktrini", 1), (1948, "1948", "Marshall\nyardımı", -1),
           (1949, "1949", "Avrupa\nKonseyi", 1), (1950, "1950", "Kore'ye\nasker", -1),
           (1952, "1952", "NATO\nüyeliği", 1), (1953.5, "1953-54", "Balkan\nPaktı", -1),
           (1955, "1955", "Bağdat\nPaktı", 1)]
for x, yil, ad, yon in olaylar:
    ax.plot([x, x], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(x, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(x, y, yil, ha="center", va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(x, y + 0.45 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
