import sys; sys.path.insert(0, "tools")
from cizim import *

# Alışılmış ve alışılmamış bağdaştırma: sıfatlar soldan, adlar sağdan; yeşil düz çizgi alışılmış, kırmızı kesikli alışılmamış
fig, ax = sekil(6.2, 3.6)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, 4.4); ax.axis("off")

sifatlar = ["mavi", "soğuk", "kırık"]
adlar = ["gökyüzü", "su", "bardak", "yalnızlık", "saat"]
ys = {s: 3.4 - i * 1.4 for i, s in enumerate(sifatlar)}
ya = {a: 3.8 - i * 0.95 for i, a in enumerate(adlar)}

def kutu(x, y, metin, renk, dolgu):
    ax.add_patch(patches.FancyBboxPatch((x - 1.0, y - 0.3), 2.0, 0.6, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor=dolgu, edgecolor=renk, lw=1.2, zorder=3))
    ax.text(x, y, metin, ha="center", va="center", fontsize=12, color=renk, zorder=4)

alisilmis = [("mavi", "gökyüzü"), ("soğuk", "su"), ("kırık", "bardak")]
alisilmamis = [("mavi", "yalnızlık"), ("kırık", "saat")]
for s, a in alisilmis:
    ax.plot([2.0, 7.0], [ys[s], ya[a]], color=YESIL, lw=2, zorder=1)
for s, a in alisilmamis:
    ax.plot([2.0, 7.0], [ys[s], ya[a]], color=KIRMIZI, lw=2, ls=(0, (4, 3)), zorder=1)
for s in sifatlar: kutu(1.0, ys[s], s, MAVI, MAVI_ACIK)
for a in adlar: kutu(8.0, ya[a], a, SOLUK, "#f4f2ee")

ax.plot([0.6, 1.4], [-0.35, -0.35], color=YESIL, lw=2)
ax.text(1.6, -0.35, "alışılmış", va="center", fontsize=11, color=YESIL)
ax.plot([4.6, 5.4], [-0.35, -0.35], color=KIRMIZI, lw=2, ls=(0, (4, 3)))
ax.text(5.6, -0.35, "alışılmamış", va="center", fontsize=11, color=KIRMIZI)
kaydet(fig, __file__)
