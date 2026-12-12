import sys; sys.path.insert(0, "tools")
from cizim import *

# 1815-1878 Osmanlı'ya yönelik tehditler zaman şeridi (ölçekli)
fig, ax = sekil(6.4, 3.4)
ax.set_xlim(1808, 1886); ax.set_ylim(-3.0, 2.8); ax.axis("off")
ax.add_patch(patches.Rectangle((1815, -0.12), 1878 - 1815, 0.24, color=CIZGI, lw=0))
ax.add_patch(patches.Rectangle((1853, -0.2), 3, 0.4, color=KIRMIZI, lw=0))
olaylar = [(1815, "Viyana\nKongresi", 1, "center"), (1821, "Mora\nİsyanı", -1, "right"),
           (1827, "Navarin", 1, "center"), (1829, "Edirne\nAntl.", -1, "left"),
           (1854.5, "Kırım Savaşı\nParis Antl.", 1, "center"), (1876, "İstanbul\nKonferansı", -1, "right"),
           (1878, "Ayastefanos\nBerlin", 1, "center")]
for yil, ad, yon, ha in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=MAVI, markersize=7, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, "1853-56" if yil == 1854.5 else str(yil), ha=ha, va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
