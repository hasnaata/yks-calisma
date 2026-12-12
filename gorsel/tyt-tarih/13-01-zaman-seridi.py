import sys; sys.path.insert(0, "tools")
from cizim import *

# Orta Çağ sonundan Vestfalya'ya Avrupa'da değişim (yıllar gerçek aralıklarla)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(1320, 1680); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.plot([1330, 1670], [0, 0], color=CIZGI, lw=3, solid_capstyle="round")
ax.add_patch(patches.Rectangle((1618, -0.13), 30, 0.26, color=KIRMIZI, lw=0))
olaylar = [(1347, "Veba\nsalgını", 1, KIRMIZI), (1453, "İstanbul'un\nFethi", -1, MAVI), (1517, "Luther'in\n95 Tezi", 1, YESIL),
           (1555, "Augsburg", -1, SARI), (1618, "Otuz Yıl\nSavaşları", 1, KIRMIZI), (1648, "Vestfalya", -1, SARI)]
for yil, ad, yon, renk in olaylar:
    ax.plot([yil, yil], [0, 0.9 * yon], color=renk, lw=1.2)
    ax.plot(yil, 0, "o", color=renk, markersize=7, markeredgecolor="white")
    va = "bottom" if yon > 0 else "top"
    ax.text(yil, 0.95 * yon, str(yil), ha="center", va=va, fontsize=11, fontweight="bold", color=renk)
    ax.text(yil, 1.45 * yon, ad, ha="center", va=va, fontsize=10, color=YAZI)
kaydet(fig, __file__)
