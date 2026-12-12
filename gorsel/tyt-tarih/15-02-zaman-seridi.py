import sys; sys.path.insert(0, "tools")
from cizim import *

# Osmanlı'da demokratikleşme belgeleri zaman şeridi (ölçekli: yıllar gerçek aralıklarla yerleştirildi)
fig, ax = sekil(6.4, 3.4)
ax.set_xlim(1795, 1922); ax.set_ylim(-3.0, 2.8); ax.axis("off")
ax.add_patch(patches.Rectangle((1808, -0.12), 1909 - 1808, 0.24, color=CIZGI, lw=0))
ax.add_patch(patches.Rectangle((1876, -0.12), 1878 - 1876, 0.24, color=YESIL, lw=0))
ax.add_patch(patches.Rectangle((1908, -0.12), 1909 - 1908, 0.24, color=YESIL, lw=0))
olaylar = [(1808, "Sened-i\nİttifak", 1, "center"), (1839, "Tanzimat\nFermanı", -1, "center"),
           (1856, "Islahat\nFermanı", 1, "center"), (1876, "Kanun-ı Esasi\nI. Meşrutiyet", -1, "right"),
           (1878, "Meclis\ntatil edilir", 1, "center"), (1908, "II. Meşrutiyet", -1, "center"),
           (1909, "Anayasa\ndeğişikliği", 1, "center")]
for yil, ad, yon, ha in olaylar:
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=MAVI, markersize=7, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha=ha, va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(yil, y + 0.45 * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
