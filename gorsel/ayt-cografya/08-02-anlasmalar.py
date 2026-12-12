import sys; sys.path.insert(0, "tools")
from cizim import *

# Küresel iklim değişikliğiyle uluslararası mücadele: dikey zaman şeridi (MEBİ konu özeti).
olaylar = [
    (1985, "Viyana Sözleşmesi"),
    (1987, "Montreal Protokolü"),
    (1988, "IPCC (Hükûmetlerarası İklim Değişikliği Paneli)"),
    (1992, "BM İklim Değişikliği Çerçeve Sözleşmesi"),
    (1997, "Kyoto Protokolü"),
    (2015, "Paris Anlaşması"),
]
fig, ax = sekil(6.5, 3.6)
n = len(olaylar)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, n - 0.4); ax.axis("off")
ax.plot([1.6, 1.6], [0, n - 1], color=CIZGI, lw=2, zorder=0)
for i, (yil, ad) in enumerate(olaylar):
    y = n - 1 - i
    renk = YESIL if yil == 2015 else MAVI
    ax.plot(1.6, y, "o", color=renk, ms=10)
    ax.text(1.2, y, str(yil), ha="right", va="center", fontsize=12, color=renk, fontweight="bold")
    ax.text(2.0, y, ad, ha="left", va="center", fontsize=12, color=YAZI)
kaydet(fig, __file__)
