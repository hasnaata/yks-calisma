import sys; sys.path.insert(0, "tools")
from cizim import *

# Atatürk dönemi dış politika zaman şeridi (ölçekli değil: olaylar eşit aralıkla dizildi)
fig, ax = sekil(6.4, 3.3)
ax.set_xlim(-0.6, 7.6); ax.set_ylim(-2.9, 2.7); ax.axis("off")
ax.plot([-0.4, 7.4], [0, 0], color=CIZGI, lw=3, solid_capstyle="round")
olaylar = [("1926", "Ankara Antl.\nMusul", 1, KIRMIZI), ("1928", "borç\nantlaşması", -1, SARI),
           ("1930", "Ankara Antl.\nYunanistan", 1, MAVI), ("1932", "Milletler\nCemiyeti", -1, YESIL),
           ("1934", "Balkan\nAntantı", 1, YESIL), ("1936", "Montrö", -1, YESIL),
           ("1937", "Sadabat\nPaktı", 1, YESIL), ("1939", "Hatay\nkatıldı", -1, SARI)]
for i, (yil, ad, yon, renk) in enumerate(olaylar):
    ax.plot([i, i], [0, 0.8 * yon], color=SOLUK, lw=1)
    ax.plot(i, 0, "o", color=renk, markersize=9, markeredgecolor="white")
    ax.text(i, 0.85 * yon, yil, ha="center", va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold", color=renk)
    ax.text(i, 1.3 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=9.5, color=YAZI)
kaydet(fig, __file__)
