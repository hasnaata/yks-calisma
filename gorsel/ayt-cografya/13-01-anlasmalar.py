import sys; sys.path.insert(0, "tools")
from cizim import *

olaylar = [
    (1971, "Ramsar Sözleşmesi", "sulak alanlar", YESIL),
    (1972, "Stockholm Konferansı", "ilk dünya çevre konferansı", MAVI),
    (1972, "UNESCO Dünya Mirası Sözleşmesi", "kültürel ve doğal miras", SARI),
    (1973, "CITES", "yaban hayvan ve bitki ticareti", YESIL),
    (1992, "Rio Konferansı", "CBD, UNCCD, UNFCCC", MAVI),
    (1997, "Kyoto Protokolü", "iklim; 2005'te yürürlükte", KIRMIZI),
    (1998, "Rotterdam Sözleşmesi", "tehlikeli kimyasallar", SARI),
    (2015, "Paris Anlaşması", "iklim; 2 °C sınırı", KIRMIZI),
]
fig, ax = sekil(6.0, 6.2)
ax.axis("off")
n = len(olaylar)
ax.set_xlim(0, 10); ax.set_ylim(-0.7, n - 0.3)
ax.plot([1.9, 1.9], [-0.3, n - 0.7], color=CIZGI, lw=3, zorder=1)
for i, (yil, ad, not_, renk) in enumerate(olaylar):
    y = n - 1 - i
    ax.plot(1.9, y, "o", color=renk, markersize=12, zorder=3)
    ax.text(1.4, y, str(yil), ha="right", va="center", fontsize=14, fontweight="bold", color=renk)
    ax.text(2.4, y + 0.13, ad, ha="left", va="center", fontsize=14, color=YAZI)
    ax.text(2.4, y - 0.25, not_, ha="left", va="center", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
