import sys; sys.path.insert(0, "tools")
from cizim import *

# 1596-1700 arası olaylar. Ölçekli değil: olaylar eşit aralıklı dizilir.
# Renk: mavi Avusturya, yeşil Lehistan ve Rusya, sarı Venedik ve İran, kırmızı kayıp dönemi
olaylar = [("1596", "Haçova", MAVI), ("1606", "Zitvatorok", MAVI),
           ("1621", "Hotin", YESIL), ("1639", "Kasr-ı\nŞirin", SARI),
           ("1664", "Vasvar", MAVI), ("1669", "Girit'in\nfethi", SARI),
           ("1672", "Bucaş", YESIL), ("1681", "Bahçesaray", YESIL),
           ("1683", "II. Viyana\nKuşatması", KIRMIZI), ("1699", "Karlofça", KIRMIZI),
           ("1700", "İstanbul", KIRMIZI)]
fig, ax = sekil(6.5, 3.0)
n = len(olaylar)
ax.set_xlim(-0.7, n - 0.3); ax.set_ylim(-2.3, 2.0); ax.axis("off")
ax.annotate("", xy=(n - 0.35, 0), xytext=(-0.65, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for x, (yil, olay, renk) in enumerate(olaylar):
    ust = x % 2 == 0
    ax.plot([x], [0], "o", color=renk, ms=9, zorder=3)
    ax.plot([x, x], [0, 0.45 if ust else -0.45], color=renk, lw=1.2)
    if ust:
        ax.text(x, 0.55, yil, ha="center", va="bottom", fontsize=11, fontweight="bold", color=renk)
        ax.text(x, 1.0, olay, ha="center", va="bottom", fontsize=10, color=YAZI)
    else:
        ax.text(x, -0.55, yil, ha="center", va="top", fontsize=11, fontweight="bold", color=renk)
        ax.text(x, -1.0, olay, ha="center", va="top", fontsize=10, color=YAZI)
kaydet(fig, __file__)
