import sys; sys.path.insert(0, "tools")
from cizim import *

# Aralık 1920 - Ekim 1922 arası başlıca muharebe ve antlaşmalar (ölçekli: ay düzeyinde)
fig, ax = sekil(6.4, 3.9)
ax.set_xlim(1920.75, 1922.95); ax.set_ylim(-3.4, 3.4); ax.axis("off")
ax.add_patch(patches.Rectangle((1920.85, -0.1), 2.05, 0.2, color=CIZGI, lw=0))
for y in (1921, 1922):
    ax.plot([y, y], [-0.25, 0.25], color=SOLUK, lw=1)
    ax.text(y, -0.35, str(y), ha="center", va="top", fontsize=9, color=SOLUK)
olaylar = [  # (zaman, metin, yön, yükseklik, hizalama, renk)
    (1920.92, "Gümrü\nAntlaşması", 1, 1.0, "left", KIRMIZI),
    (1921.02, "I. İnönü", -1, 1.0, "left", MAVI),
    (1921.25, "II. İnönü", 1, 2.1, "center", MAVI),
    (1921.55, "Kütahya-\nEskişehir", -1, 1.0, "center", SARI),
    (1921.69, "Sakarya", 1, 1.0, "center", MAVI),
    (1921.80, "Kars ve\nAnkara Ant.", -1, 2.3, "center", KIRMIZI),
    (1922.65, "Büyük\nTaarruz", 1, 1.0, "center", MAVI),
    (1922.78, "Mudanya", -1, 1.0, "center", KIRMIZI),
]
for t, ad, yon, h, ha, renk in olaylar:
    ax.plot([t, t], [0, h * yon], color=SOLUK, lw=1)
    ax.plot(t, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=5)
    ax.text(t, (h + 0.1) * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=renk, fontweight="bold")
kaydet(fig, __file__)
