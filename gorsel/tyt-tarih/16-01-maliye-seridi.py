import sys; sys.path.insert(0, "tools")
from cizim import *

# Osmanlı maliyesinde açığı kapatma çareleri (ölçekli: yıllar gerçek aralıklarla; XVII. yüzyıl bir bant olarak)
fig, ax = sekil(6.4, 3.6)
ax.set_xlim(1590, 1935); ax.set_ylim(-3.2, 3.0); ax.axis("off")
ax.add_patch(patches.Rectangle((1600, -0.12), 1930 - 1600, 0.24, color=CIZGI, lw=0))
ax.add_patch(patches.Rectangle((1600, -0.12), 100, 0.24, color=SARI, lw=0))
ax.text(1650, 0.35, "XVII. yüzyıl", ha="center", va="bottom", fontsize=12, fontweight="bold", color=SARI)
ax.text(1650, 0.95, "Tımar yerine\niltizam", ha="center", va="bottom", fontsize=10, color=SOLUK)
olaylar = [(1775, "Esham\n(iç borç)", -1, "center"), (1838, "Balta\nLimanı", 1, "right"),
           (1854, "İlk dış\nborç", -1, "center"), (1881, "Muharrem\nKararnamesi", 1, "left"),
           (1923, "Lozan: idare\nkaldırılır", -1, "center")]
for yil, ad, yon, ha in olaylar:
    renk = KIRMIZI if yil in (1854, 1881) else MAVI
    ax.plot([yil, yil], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(yil, 0, "o", color=renk, markersize=8, markeredgecolor="white")
    y = 1.0 * yon
    ax.text(yil, y, str(yil), ha=ha, va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold", color=renk)
    ax.text(yil, y + 0.45 * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
