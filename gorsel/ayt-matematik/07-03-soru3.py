import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma 3: bazı dal olasılıkları verilmemiş ağaç
fig, ax = sekil(5.0, 4.4)
ax.axis("off"); ax.set_xlim(-0.6, 7.6); ax.set_ylim(-0.6, 8.6)

def dal(p, q, etiket, yukari=True):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, shrinkA=14, shrinkB=14))
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ax.text(mx - 0.15, my + (0.5 if yukari else -0.5), etiket, ha="center", va="center", fontsize=18,
            color=KIRMIZI if etiket == "?" else YAZI)

kok = (0.0, 4)
ax.plot(*kok, "o", color=SOLUK, markersize=8)
a, a2 = (3.0, 6.2), (3.0, 1.8)
ax.text(*a, "A", ha="center", va="center", fontsize=16, color=MAVI, fontweight="bold")
ax.text(*a2, "A'", ha="center", va="center", fontsize=16, color=MAVI, fontweight="bold")
dal(kok, a, r"$\frac{1}{3}$"); dal(kok, a2, "?", yukari=False)
for i, (p, ad, et, y) in enumerate([(a, "B", r"$\frac{3}{4}$", 7.7), (a, "B'", "?", 4.9),
                                     (a2, "B", "?", 3.1), (a2, "B'", r"$\frac{1}{2}$", 0.3)]):
    q = (6.6, y)
    ax.text(*q, ad, ha="center", va="center", fontsize=16, color=YESIL, fontweight="bold")
    dal(p, q, et, yukari=(i % 2 == 0))
kaydet(fig, __file__)
