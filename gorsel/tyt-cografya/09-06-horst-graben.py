import sys; sys.path.insert(0, "tools")
from cizim import *

# Faylar horsttan dışa doğru eğimlidir: horst altta geniş, üstte dar.
# Batı Anadolu'da horst ve graben: kırıklarla yükselen blok dağ, çöken blok ova olur (şematik kesit, kuzey solda).
fig, ax = sekil(6.4, 3.5)
ax.axis("off")
taban = 0
# bloklar: (sol üst x, sağ üst x, sol alt x, sağ alt x, üst y)
blok = [(-0.4, 2.34, -0.4, 2.2, 1.2), (2.6, 5.4, 2.2, 5.8, 3.4), (5.64, 8.4, 5.8, 8.4, 1.4)]
for i, (a, b, c, d, y) in enumerate(blok):
    renk = SARI_ACIK if i == 1 else "#efe3c8"
    ax.add_patch(patches.Polygon([(c, taban), (d, taban), (b, y), (a, y)], fc=renk, ec=SARI, lw=1.5))
for (x0, x1) in ((2.18, 2.62), (5.82, 5.38)):
    ax.plot([x0, x1], [taban - 0.15, 3.55], color=KIRMIZI, lw=2.2)
# alüvyon dolgusu
for (a, b, y) in ((-0.4, 2.34, 1.2), (5.64, 8.4, 1.4)):
    ax.add_patch(patches.Rectangle((a, y), b - a, 0.25, fc="#d8c79a", ec="none"))
    ax.plot([(a + b) / 2 - 0.15, (a + b) / 2 + 0.15], [y + 0.27] * 2, color="#3f7fd0", lw=4)
ax.text(4.0, 3.65, "Horst (dağ)", ha="center", fontsize=12, weight="bold")
ax.text(4.0, 2.4, "Bozdağlar", ha="center", fontsize=12, color=SOLUK)
ax.text(0.9, 1.85, "Graben (ova)", ha="center", fontsize=12, weight="bold")
ax.text(0.9, 0.55, "Gediz Ovası", ha="center", fontsize=11, color=SOLUK)
ax.text(7.1, 2.05, "Graben (ova)", ha="center", fontsize=12, weight="bold")
ax.text(7.1, 0.75, "Küçük Menderes\nOvası", ha="center", fontsize=11, color=SOLUK, va="center")
ax.text(2.75, 0.25, "Fay", fontsize=11, color=KIRMIZI)
ax.text(-0.4, -0.45, "Kuzey", fontsize=11, color=SOLUK)
ax.text(8.4, -0.45, "Güney", fontsize=11, color=SOLUK, ha="right")
ax.set_xlim(-0.5, 8.5); ax.set_ylim(-0.6, 4.1); ax.set_aspect("equal")
kaydet(fig, __file__)
