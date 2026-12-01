import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç kimyasal indikatörün asidik, nötr ve bazik ortamdaki renkleri (deney tüpleri).
PEMBE, MOR, SARI_R, KIRMIZI_R = "#e0559f", "#7d4f9e", "#f2c230", "#d0342c"
RENKSIZ = "white"
satirlar = [("Turnusol", [KIRMIZI_R, MOR, MAVI], ["kırmızı", "mor", "mavi"]),
            ("Fenolftalein", [RENKSIZ, RENKSIZ, PEMBE], ["renksiz", "renksiz", "pembe"]),
            ("Metil oranj", [KIRMIZI_R, SARI_R, SARI_R], ["kırmızı", "sarı", "sarı"])]
sutunlar = [("Asit", KIRMIZI), ("Nötr", YAZI), ("Baz", MAVI)]

fig, ax = sekil(6.2, 5.6)
ax.set_aspect("equal"); ax.axis("off")
for j, (ad, r) in enumerate(sutunlar):
    ax.text(2.6 + j * 1.6, 0.35, ad, ha="center", va="center", fontsize=14, fontweight="bold", color=r)
for i, (ad, renkler, yazilar) in enumerate(satirlar):
    y0 = -0.4 - i * 2.05
    ax.text(1.45, y0 - 0.75, ad, ha="right", va="center", fontsize=13, fontweight="bold")
    for j, (c, yz) in enumerate(zip(renkler, yazilar)):
        x = 2.6 + j * 1.6
        # tüp: üstü açık, altı yuvarlak
        ax.add_patch(patches.FancyBboxPatch((x - 0.22, y0 - 1.25), 0.44, 0.75, boxstyle="round,pad=0,rounding_size=0.2",
                                            fc=c, ec="none", zorder=2))
        ax.plot([x - 0.25, x - 0.25], [y0, y0 - 1.1], color=SOLUK, lw=1.8, zorder=3)
        ax.plot([x + 0.25, x + 0.25], [y0, y0 - 1.1], color=SOLUK, lw=1.8, zorder=3)
        ax.add_patch(patches.Arc((x, y0 - 1.1), 0.5, 0.4, theta1=180, theta2=360, color=SOLUK, lw=1.8, zorder=3))
        ax.text(x, y0 - 1.55, yz, ha="center", va="top", fontsize=11.5, color=YAZI)
ax.set_xlim(-0.2, 6.4); ax.set_ylim(-6.6, 0.7)
kaydet(fig, __file__)
