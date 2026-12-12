import sys; sys.path.insert(0, "tools")
from cizim import *

# Kıbrıs sorununun zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(1951, 1987); ax.set_ylim(-2.9, 2.6); ax.axis("off")
ax.add_patch(patches.Rectangle((1955, -0.12), 1983 - 1955, 0.24, color=CIZGI, lw=0))
olaylar = [(1955, "EOKA", 1, YAZI), (1957, "TMT", -1, YAZI), (1959, "Zürih", 1, YAZI),
           (1963, "Kanlı\nNoel", -1, KIRMIZI), (1967, "Geçici Türk\nYönetimi", 1, YAZI),
           (1974, "Barış\nHarekâtı", -1, KIRMIZI), (1975, "Federe\nDevlet", 1, YAZI), (1983, "KKTC", -1, MAVI)]
for yil, ad, yon, renk in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=6, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha="center", va="bottom" if yon > 0 else "top", fontsize=11, fontweight="bold", color=renk)
    ax.text(yil, y + 0.45 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
