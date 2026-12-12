import sys; sys.path.insert(0, "tools")
from cizim import *

# Osmanlı'da darbe girişimleri zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 3.4)
ax.set_xlim(1860, 1920); ax.set_ylim(-3.0, 2.8); ax.axis("off")
ax.add_patch(patches.Rectangle((1867, -0.12), 1913 - 1867, 0.24, color=CIZGI, lw=0))
olaylar = [(1867, "Âli Paşa'ya\ngirişim", 1, "center", KIRMIZI), (1876, "Abdülaziz\nindirilir", -1, "center", YESIL),
           (1908, "II. Meşrutiyet", 1, "right", MAVI), (1909, "31 Mart\nVakası", -1, "center", KIRMIZI),
           (1913, "Bâbıâli\nBaskını", 1, "left", YESIL)]
for yil, ad, yon, ha, renk in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=8, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha=ha, va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
ax.plot(1866, -2.55, "o", color=YESIL, markersize=8, markeredgecolor="white")
ax.text(1867.5, -2.55, "başarılı", va="center", fontsize=10, color=YESIL)
ax.plot(1880, -2.55, "o", color=KIRMIZI, markersize=8, markeredgecolor="white")
ax.text(1881.5, -2.55, "başarısız", va="center", fontsize=10, color=KIRMIZI)
ax.plot(1895, -2.55, "o", color=MAVI, markersize=8, markeredgecolor="white")
ax.text(1896.5, -2.55, "askerî baskı", va="center", fontsize=10, color=MAVI)
kaydet(fig, __file__)
