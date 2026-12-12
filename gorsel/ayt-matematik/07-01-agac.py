import sys; sys.path.insert(0, "tools")
from cizim import *

# Torbada 4 kırmızı, 6 mavi. İadesiz iki çekiliş.
fig, ax = sekil(6.0, 3.8)
ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
def dal(x1, y1, x2, y2, oran, renk=SOLUK):
    ax.plot([x1, x2], [y1, y2], color=renk, lw=1.6)
    ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.28, oran, ha="center", va="bottom", fontsize=12, color=renk)
def kutu(x, y, s, renk, zemin):
    ax.text(x, y, s, ha="center", va="center", fontsize=12, color=renk,
            bbox=dict(boxstyle="round,pad=0.3", fc=zemin, ec=renk))
kutu(0.8, 3.1, "Başla", SOLUK, "white")
dal(1.4, 3.1, 3.6, 4.7, "4/10", KIRMIZI); dal(1.4, 3.1, 3.6, 1.5, "6/10", MAVI)
kutu(4.0, 4.7, "1. K", KIRMIZI, KIRMIZI_ACIK); kutu(4.0, 1.5, "1. M", MAVI, MAVI_ACIK)
dal(4.5, 4.7, 6.7, 5.6, "3/9", KIRMIZI); dal(4.5, 4.7, 6.7, 3.8, "6/9", MAVI)
dal(4.5, 1.5, 6.7, 2.4, "4/9", KIRMIZI); dal(4.5, 1.5, 6.7, 0.6, "5/9", MAVI)
kutu(7.1, 5.6, "2. K", KIRMIZI, KIRMIZI_ACIK); kutu(7.1, 3.8, "2. M", MAVI, MAVI_ACIK)
kutu(7.1, 2.4, "2. K", KIRMIZI, KIRMIZI_ACIK); kutu(7.1, 0.6, "2. M", MAVI, MAVI_ACIK)
ax.text(7.8, 5.6, "4/10 · 3/9 = 2/15", ha="left", va="center", fontsize=12, color=YESIL, fontweight="bold")
kaydet(fig, __file__)
