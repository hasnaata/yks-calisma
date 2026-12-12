import sys; sys.path.insert(0, "tools")
from cizim import *

# Cumhuriyet Dönemi romanı: üç dönem ve iki uzun eğilim (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 3.0)
ax.set_xlim(1918, 2003); ax.set_ylim(-3.3, 1.6); ax.axis("off")
donemler = [(1923, 1950, MAVI, MAVI_ACIK, "1923–1950"), (1950, 1980, YESIL, YESIL_ACIK, "1950–1980"),
            (1980, 2000, SARI, SARI_ACIK, "1980 sonrası")]
for a, b, renk, acik, ad in donemler:
    ax.add_patch(patches.Rectangle((a, 0.2), b - a, 0.7, facecolor=acik, edgecolor=renk, lw=1.2))
    ax.text((a + b) / 2, 0.55, ad, ha="center", va="center", fontsize=10.5, color=renk, fontweight="bold")
ax.text(1936.5, 1.05, "gözlemci gerçekçilik", ha="center", va="bottom", fontsize=9, color=SOLUK)
ax.text(1990, 1.05, "postmodern roman", ha="center", va="bottom", fontsize=9, color=SOLUK)
seritler = [(1930, 1980, -0.9, KIRMIZI, "Toplumcu gerçekçi roman: 1930'lar–1980'ler"),
            (1970, 2000, -2.2, MAVI, "Modernist roman: 1970'lerden itibaren")]
for a, b, y, renk, ad in seritler:
    ax.add_patch(patches.Rectangle((a, y), b - a, 0.28, color=renk, lw=0))
    ax.text(b if a == 1970 else a, y - 0.12, ad, ha="right" if a == 1970 else "left", va="top", fontsize=9, color=renk)
ax.annotate("", xy=(2002, -2.06), xytext=(2000, -2.06), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.5))
for yil in (1923, 1950, 1980):
    ax.text(yil, 0.12, str(yil), ha="center", va="top", fontsize=9.5, fontweight="bold")
kaydet(fig, __file__)
