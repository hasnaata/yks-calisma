import sys; sys.path.insert(0, "tools")
from cizim import *

# Osmanlı Devleti'nin I. Dünya Savaşı (1914-1918): önemli gelişmeler (ölçekli, ay düzeyinde)
fig, ax = sekil(6.4, 4.0)
ax.set_xlim(1914.3, 1919.1); ax.set_ylim(-3.6, 3.6); ax.axis("off")
ax.add_patch(patches.Rectangle((1914.5, -0.1), 4.4, 0.2, color=CIZGI, lw=0))
for y in range(1915, 1919):
    ax.text(y, -0.25, str(y), ha="center", va="top", fontsize=9, color=SOLUK)
olaylar = [  # (zaman, metin, yön, yükseklik, hizalama, renk)
    (1914.58, "Almanya ile\nittifak", 1, 1.0, "left", MAVI),
    (1915.21, "18 Mart\nÇanakkale", -1, 1.0, "center", YESIL),
    (1916.33, "Kut'ül-Amâre\nzaferi", 1, 1.0, "center", YESIL),
    (1916.45, "Hicaz\nisyanı", -1, 2.2, "center", KIRMIZI),
    (1917.20, "Bağdat'ın\nkaybı", -1, 1.0, "center", KIRMIZI),
    (1918.17, "Brest-\nLitovsk", 1, 1.0, "center", MAVI),
    (1918.71, "Bakü", -1, 1.0, "center", YESIL),
    (1918.83, "Mondros", 1, 2.2, "right", KIRMIZI),
]
for t, ad, yon, h, ha, renk in olaylar:
    ax.plot([t, t], [0, h * yon], color=SOLUK, lw=1)
    ax.plot(t, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=5)
    ax.text(t, (h + 0.1) * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=renk, fontweight="bold")
kaydet(fig, __file__)
