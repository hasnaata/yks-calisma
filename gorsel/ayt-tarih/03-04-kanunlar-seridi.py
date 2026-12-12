import sys; sys.path.insert(0, "tools")
from cizim import *

# Derste geçen üç kanunun zaman şeridi (ölçekli). 12 Levha yaklaşık MÖ 450; Justinianus 527-565; Cengiz Han 1206-1227.
fig, ax = sekil(6.4, 3.0)
ax.set_xlim(-620, 1420); ax.set_ylim(-2.6, 2.4); ax.axis("off")
ax.add_patch(patches.Rectangle((-600, -0.1), 375 + 600, 0.2, color=SARI, lw=0))
ax.add_patch(patches.Rectangle((375, -0.1), 1400 - 375, 0.2, color=MAVI, lw=0))
ax.text(-110, -0.35, "İlk Çağ", ha="center", va="top", fontsize=11, color=SARI)
ax.text(1000, -0.35, "Orta Çağ", ha="center", va="top", fontsize=11, color=MAVI)
ax.plot([375, 375], [-0.3, 0.3], color=YAZI, lw=1.5)
ax.text(375, -0.95, "375", ha="center", va="top", fontsize=10, color=SOLUK)
olaylar = [(-450, "MÖ 450 dolayı", "12 Levha\nKanunları", 1),
           (546, "527–565", "Justinianus\nKanunları", 1),
           (1216, "1206–1227", "Cengiz Han\nYasası", 1)]
for x, yil, ad, yon in olaylar:
    ax.plot([x, x], [0, 0.95 * yon], color=SOLUK, lw=1)
    ax.plot(x, 0, "o", color=YAZI, markersize=7, markeredgecolor="white")
    ax.text(x, 1.0, yil, ha="center", va="bottom", fontsize=12, fontweight="bold")
    ax.text(x, 1.45, ad, ha="center", va="bottom", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
