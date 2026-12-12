import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye-AB ilişkileri zaman şeridi (ölçekli değil: olaylar eşit aralıklı, sıra doğru)
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(-0.2, 6.2); ax.set_ylim(-2.4, 2.4); ax.axis("off")
ax.annotate("", xy=(6.15, 0), xytext=(-0.15, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
olaylar = [
    ("1963", "Ankara\nAntlaşması", 1, MAVI),
    ("1987", "tam üyelik\nbaşvurusu", -1, SARI),
    ("1996", "Gümrük\nBirliği", 1, SARI),
    ("1999", "Helsinki:\nadaylık", -1, YESIL),
    ("2004", "Brüksel\nZirvesi", 1, YESIL),
    ("2005", "müzakereler\nbaşladı", -1, KIRMIZI),
]
for i, (yil, ad, yon, renk) in enumerate(olaylar):
    x = 0.5 + i
    ax.plot([x, x], [0, 0.5 * yon], color=renk, lw=1.6)
    ax.plot(x, 0, "o", color=renk, markersize=8)
    ax.text(x, 0.6 * yon, yil + "\n" + ad if yon > 0 else yil + "\n" + ad, ha="center",
            va="bottom" if yon > 0 else "top", fontsize=11, color=YAZI, linespacing=1.2)
kaydet(fig, __file__)
