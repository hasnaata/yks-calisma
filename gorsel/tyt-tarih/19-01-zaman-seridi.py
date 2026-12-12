import sys; sys.path.insert(0, "tools")
from cizim import *

# Kasım 1922 - Şubat 1926: siyasi ve hukuki inkılaplar (ölçekli: ay düzeyinde)
fig, ax = sekil(6.4, 3.9)
ax.set_xlim(1922.55, 1926.45); ax.set_ylim(-3.4, 3.4); ax.axis("off")
ax.add_patch(patches.Rectangle((1922.7, -0.1), 3.65, 0.2, color=CIZGI, lw=0))
for y in (1923, 1924, 1925, 1926):
    ax.plot([y, y], [-0.25, 0.25], color=SOLUK, lw=1)
    ax.text(y, -0.35, str(y), ha="center", va="top", fontsize=9, color=SOLUK)
olaylar = [  # (zaman, metin, yön, yükseklik, hizalama, renk)
    (1922.83, "Saltanat\nkaldırıldı", 1, 1.0, "center", KIRMIZI),
    (1923.78, "Ankara\nbaşkent", -1, 1.0, "right", MAVI),
    (1923.83, "Cumhuriyet", 1, 1.0, "center", MAVI),
    (1924.17, "Halifelik\nkaldırıldı", -1, 2.2, "center", KIRMIZI),
    (1924.30, "1924\nAnayasası", 1, 2.2, "left", MAVI),
    (1925.85, "Hukuk\nMektebi", -1, 1.0, "center", YESIL),
    (1926.13, "Medeni\nKanun", 1, 1.0, "center", YESIL),
]
for t, ad, yon, h, ha, renk in olaylar:
    ax.plot([t, t], [0, h * yon], color=SOLUK, lw=1)
    ax.plot(t, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=5)
    ax.text(t, (h + 0.1) * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=renk, fontweight="bold")
kaydet(fig, __file__)
