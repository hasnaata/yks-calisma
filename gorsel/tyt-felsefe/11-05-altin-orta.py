import sys; sys.path.insert(0, "tools")
from cizim import *

# Aristoteles'in altın ortası: erdem iki kötü uç arasındaki orta noktadır
fig, ax = sekil(6.5, 3.4)
ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis("off")

def satir(y, sol, orta, sag, konu):
    ax.text(5.0, y + 0.72, konu, ha="center", va="bottom", fontsize=10.5, color=SOLUK)
    ax.annotate("", xy=(9.7, y), xytext=(0.3, y),
                arrowprops=dict(arrowstyle="<|-|>", color=SOLUK, lw=1.6, mutation_scale=14))
    for x, ad, renk, dolgu in ((1.6, sol, KIRMIZI, KIRMIZI_ACIK), (5.0, orta, YESIL, YESIL_ACIK),
                               (8.4, sag, KIRMIZI, KIRMIZI_ACIK)):
        ax.text(x, y, ad, ha="center", va="center", fontsize=11.5,
                fontweight="bold" if renk == YESIL else "normal", color=renk,
                bbox=dict(boxstyle="round,pad=0.35", facecolor=dolgu, edgecolor=renk, lw=1.4))

satir(3.0, "cimrilik", "cömertlik", "savurganlık", "para harcama")
satir(0.9, "korkaklık", "cesaret", "atılganlık", "tehlike karşısında")
ax.text(1.6, 0.05, "eksiklik", ha="center", fontsize=10, color=KIRMIZI)
ax.text(5.0, 0.05, "altın orta (erdem)", ha="center", fontsize=10, color=YESIL)
ax.text(8.4, 0.05, "aşırılık", ha="center", fontsize=10, color=KIRMIZI)
kaydet(fig, __file__)
