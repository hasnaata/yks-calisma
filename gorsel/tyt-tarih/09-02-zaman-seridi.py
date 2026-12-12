import sys; sys.path.insert(0, "tools")
from cizim import *

# Yavuz döneminin olayları (1511-1517). Ölçekli değil: olaylar eşit aralıklı dizilir.
olaylar = [("1511", "Şahkulu\nİsyanı", KIRMIZI), ("1512", "Selim\ntahta\nçıkar", MAVI),
           ("1514", "Çaldıran", YESIL), ("1515", "Turnadağ", YESIL),
           ("1516", "Mercidabık", SARI), ("1517", "Ridaniye", SARI)]
fig, ax = sekil(6.4, 2.6)
ax.set_xlim(-0.6, 5.6); ax.set_ylim(-2.3, 1.0); ax.axis("off")
ax.annotate("", xy=(5.55, 0), xytext=(-0.55, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for x, (yil, olay, renk) in enumerate(olaylar):
    ax.plot([x], [0], "o", color=renk, ms=10, zorder=3)
    ax.text(x, 0.35, yil, ha="center", va="bottom", fontsize=12, fontweight="bold", color=renk)
    ax.text(x, -0.3, olay, ha="center", va="top", fontsize=10, color=YAZI)
kaydet(fig, __file__)
