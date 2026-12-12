import sys; sys.path.insert(0, "tools")
from cizim import *

# Cumhuriyet Dönemi Türk hikâyesi: üç dönem ve 1970/1980 sonrası arayışlar (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 2.8)
ax.set_xlim(1918, 2002); ax.set_ylim(-2.6, 2.0); ax.axis("off")
donemler = [(1923, 1940, MAVI, "1923–1940", "olay hikâyesi\ngelişir, durum\nhikâyesi başlar"),
            (1940, 1960, SARI, "1940–1960", "dört eğilim"),
            (1960, 1997, YESIL, "1960 sonrası", "konu ve anlayışta\nçeşitlilik")]
for a, b, renk, ad, aciklama in donemler:
    ax.add_patch(patches.Rectangle((a, -0.15), b - a, 0.3, color=renk, lw=0))
    x = 1990 if a == 1960 else (a + b) / 2
    ax.text(x, 0.35, ad, ha="center", va="bottom", fontsize=10.5, color=renk, fontweight="bold")
    ax.text((a + b) / 2, -0.4, aciklama, ha="center", va="top", fontsize=9, color=SOLUK)
ax.annotate("", xy=(2001, 0), xytext=(1997, 0), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2))
for yil, metin in ((1970, "1970"), (1980, "1980")):
    ax.plot([yil, yil], [0.15, 1.15], color=KIRMIZI, lw=1.2)
    ax.text(yil, 1.2, metin, ha="center", va="bottom", fontsize=9.5, color=KIRMIZI, fontweight="bold")
ax.text(1975, 1.65, "yeni arayışlar, küçürek hikâye", ha="center", va="bottom", fontsize=9, color=KIRMIZI)
kaydet(fig, __file__)
