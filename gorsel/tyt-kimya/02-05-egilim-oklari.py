import sys; sys.path.insert(0, "tools")
from cizim import *

# Periyodik özelliklerin genel eğilimi: iki büyük ok
fig, ax = sekil(6.4, 5.4)
ax.set_xlim(-0.6, 18.4); ax.set_ylim(-12.6, 1.4); ax.set_aspect("equal"); ax.axis("off")
for p in range(1, 8):
    sutunlar = [1, 18] if p == 1 else ([1, 2] + list(range(13, 19)) if p <= 3 else list(range(1, 19)))
    for s in sutunlar:
        A = s <= 2 or s >= 13
        renk = "#f4f3f0" if s != 18 else "white"
        ax.add_patch(patches.Rectangle((s - 1, -p), 0.94, 0.94, facecolor=renk, edgecolor=CIZGI, lw=0.7))
# F ve Fr hücreleri
for (s, p, ad, r1, r2) in ((17, 2, "F", KIRMIZI_ACIK, KIRMIZI), (1, 7, "Fr", MAVI_ACIK, MAVI)):
    ax.add_patch(patches.Rectangle((s - 1, -p), 0.94, 0.94, facecolor=r1, edgecolor=r2, lw=1.5))
    ax.text(s - 0.53, -p + 0.45, ad, ha="center", va="center", fontsize=10, fontweight="bold", color=r2)

# Ok 1: sağ üste (kırmızı)
ax.annotate("", xy=(14.4, 0.6), xytext=(2.5, -4.2), arrowprops=dict(arrowstyle="-|>,head_width=0.5,head_length=0.8", color=KIRMIZI, lw=3.2))
# Ok 2: sol alta (mavi)
ax.annotate("", xy=(0.6, -7.7), xytext=(15.5, -3.0), arrowprops=dict(arrowstyle="-|>,head_width=0.5,head_length=0.8", color=MAVI, lw=3.2))

ax.text(9.0, -8.3, "Sağa ve yukarı doğru genellikle artar:", ha="center", va="top", fontsize=11, color=KIRMIZI, fontweight="bold")
ax.text(9.0, -9.2, "iyonlaşma enerjisi, elektronegatiflik,\nelektron ilgisi, ametalik özellik", ha="center", va="top", fontsize=10.5, color=KIRMIZI)
ax.text(9.0, -11.0, "Sola ve aşağı doğru artar:", ha="center", va="top", fontsize=11, color=MAVI, fontweight="bold")
ax.text(9.0, -11.9, "atom yarıçapı, metalik özellik", ha="center", va="top", fontsize=10.5, color=MAVI)
kaydet(fig, __file__)
