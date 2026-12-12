import sys; sys.path.insert(0, "tools")
from cizim import *

# Hz. Muhammed'in çocukluk ve gençlik yılları (dikey zaman şeridi, yaşlar eşit aralıklı değil).
olaylar = [
    ("Doğum", "Babası doğumundan önce vefat etmiş", KIRMIZI),
    ("6 yaş", "Annesini kaybeder", KIRMIZI),
    ("8 yaş", "Dedesini kaybeder; amcası Ebu Talib", SARI),
    ("Çocukluk", "Çobanlık, amcasıyla ticari seferler", MAVI),
    ("Gençlik", "El-emin lakabıyla tanınır", YESIL),
    ("20 yaş", "Hilfülfudul'a katılır", YESIL),
    ("35 yaş", "Kâbe onarımı, Hacerülesved hakemliği", YESIL),
]
fig, ax = sekil(6.4, 4.4)
n = len(olaylar)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, n - 0.4); ax.axis("off")
ax.plot([2.2, 2.2], [-0.4, n - 0.6], color=CIZGI, lw=3, zorder=1)
for i, (yas, ad, renk) in enumerate(olaylar):
    y = n - 1 - i
    ax.plot(2.2, y, "o", color=renk, markersize=11, markeredgecolor="white", markeredgewidth=1.5, zorder=3)
    ax.text(1.8, y, yas, ha="right", va="center", fontsize=12, fontweight="bold")
    ax.text(2.6, y, ad, ha="left", va="center", fontsize=12, color=renk if renk != MAVI else YAZI)
kaydet(fig, __file__)
