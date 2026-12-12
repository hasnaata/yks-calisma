import sys; sys.path.insert(0, "tools")
from cizim import *

# Türk-İslam tarihinin dönüm noktaları (ölçekli değil: olaylar eşit aralıklı)
fig, ax = sekil(6.4, 3.0)
ax.set_xlim(-0.6, 7.6); ax.set_ylim(-2.0, 2.0); ax.axis("off")
olaylar = [(751, "Talas\nSavaşı", SARI), (840, "Karahanlılar\nkuruldu", MAVI), (963, "Gazneliler\nkuruldu", MAVI),
           (1040, "Dandanakan\nSavaşı", KIRMIZI), (1048, "Pasinler\nSavaşı", KIRMIZI), (1071, "Malazgirt\nSavaşı", KIRMIZI),
           (1077, "Türkiye\nSelçuklu", MAVI), (1097, "Harzemşahlar\nkuruldu", MAVI)]
ax.annotate("", xy=(7.55, 0), xytext=(-0.55, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for i, (yil, ad, renk) in enumerate(olaylar):
    yukari = i % 2 == 0
    ax.plot(i, 0, "o", color=renk, markersize=8, markeredgecolor="white")
    ax.plot([i, i], [0, 0.45 if yukari else -0.45], color=renk, lw=1.2)
    ax.text(i, 0.55 if yukari else -0.55, str(yil), ha="center", va="bottom" if yukari else "top", fontsize=11.5, fontweight="bold", color=renk)
    ax.text(i, 1.0 if yukari else -1.0, ad, ha="center", va="bottom" if yukari else "top", fontsize=9.5, color=YAZI)
kaydet(fig, __file__)
