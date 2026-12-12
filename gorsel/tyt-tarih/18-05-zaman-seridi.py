import sys; sys.path.insert(0, "tools")
from cizim import *

# Ekim 1922 - Ekim 1923: Mudanya'dan İstanbul'un boşaltılmasına (ölçekli: ay düzeyinde)
fig, ax = sekil(6.4, 3.9)
ax.set_xlim(1922.70, 1923.85); ax.set_ylim(-3.4, 3.4); ax.axis("off")
ax.add_patch(patches.Rectangle((1922.74, -0.1), 1.06, 0.2, color=CIZGI, lw=0))
ax.plot([1923, 1923], [-0.25, 0.25], color=SOLUK, lw=1)
ax.text(1923, -0.35, "1923", ha="center", va="top", fontsize=9, color=SOLUK)
olaylar = [  # (zaman, metin, yön, yükseklik, hizalama, renk)
    (1922.78, "Mudanya", 1, 1.0, "left", KIRMIZI),
    (1922.83, "Saltanat\nkaldırıldı", -1, 1.0, "left", SARI),
    (1922.89, "Lozan\naçıldı", 1, 2.2, "center", MAVI),
    (1923.10, "Görüşmeler\nkesildi", -1, 1.6, "center", SARI),
    (1923.31, "Yeniden\nbaşladı", 1, 1.0, "center", MAVI),
    (1923.56, "Lozan\nimzalandı", -1, 1.0, "center", YESIL),
    (1923.76, "İstanbul\nboşaltıldı", 1, 1.0, "center", YESIL),
]
for t, ad, yon, h, ha, renk in olaylar:
    ax.plot([t, t], [0, h * yon], color=SOLUK, lw=1)
    ax.plot(t, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=5)
    ax.text(t, (h + 0.1) * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=renk, fontweight="bold")
kaydet(fig, __file__)
