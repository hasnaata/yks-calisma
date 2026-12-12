import sys; sys.path.insert(0, "tools")
from cizim import *

# Matbaanın yolculuğu: Avrupa'dan Osmanlı Müslümanlarına (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 2.6)
ax.set_xlim(1425, 1755); ax.set_ylim(-1.9, 2.5); ax.axis("off")
ax.add_patch(patches.Rectangle((1450, -0.1), 1729 - 1450, 0.2, color=CIZGI, lw=0))
olaylar = [(1450, "Gutenberg\n(Avrupa)", 1, MAVI), (1493, "İstanbul'da ilk\nYahudi matbaası", -1, SARI),
           (1729, "Müteferrika:\nVankulu Lügati", 1, YESIL)]
for yil, ad, yon, renk in olaylar:
    ax.plot([yil, yil], [0, 0.9 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=8, markeredgecolor="white")
    va = "bottom" if yon > 0 else "top"
    ax.text(yil, 0.95 * yon, "1450'ler" if yil == 1450 else str(yil), ha="center", va=va, fontsize=12, fontweight="bold", color=renk)
    ax.text(yil, 1.45 * yon, ad, ha="center", va=va, fontsize=10, color=SOLUK)
ax.text(1611, -0.35, "yaklaşık 280 yıl", ha="center", va="top", fontsize=11, color=KIRMIZI)
kaydet(fig, __file__)
