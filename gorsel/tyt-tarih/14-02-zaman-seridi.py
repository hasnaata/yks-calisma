import sys; sys.path.insert(0, "tools")
from cizim import *

# Osmanlı ordusunda yenileşme zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(1775, 1922); ax.set_ylim(-2.8, 2.6); ax.axis("off")
ax.add_patch(patches.Rectangle((1789, -0.12), 1909 - 1789, 0.24, color=CIZGI, lw=0))
olaylar = [(1789, "III. Selim\ntahta çıkar", 1, "center"), (1807, "Kabakçı\nİsyanı", -1, "right"),
           (1808, "Sekban-ı\nCedit", 1, "left"), (1826, "Yeniçeri kalkar\nAsâkir-i Mansûre", -1, "left"),
           (1839, "Tanzimat\nFermanı", 1, "left"), (1909, "Gayrimüslimlere\naskerlik", -1, "center")]
for yil, ad, yon, ha in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=MAVI if yil != 1909 else KIRMIZI, markersize=7, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha=ha, va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
