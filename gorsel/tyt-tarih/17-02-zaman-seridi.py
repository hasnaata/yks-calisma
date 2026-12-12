import sys; sys.path.insert(0, "tools")
from cizim import *

# 1908-1913 arası başlıca olaylar (ölçekli: ay düzeyinde gerçek aralıklar)
fig, ax = sekil(6.4, 3.8)
ax.set_xlim(1907.6, 1914.2); ax.set_ylim(-3.4, 3.4); ax.axis("off")
ax.add_patch(patches.Rectangle((1908, -0.1), 6.0, 0.2, color=CIZGI, lw=0))
for y in range(1908, 1915):
    ax.text(y, -0.25, str(y), ha="center", va="top", fontsize=9, color=SOLUK)
olaylar = [  # (zaman, metin, yön, yükseklik, hizalama, renk)
    (1908.56, "II. Meşrutiyet", 1, 1.0, "left", MAVI),
    (1909.28, "31 Mart\nOlayı", -1, 1.0, "center", SARI),
    (1911.75, "Trablusgarp\nSavaşı", 1, 1.0, "center", KIRMIZI),
    (1912.80, "Uşi; I. Balkan\nSavaşı", -1, 1.0, "center", KIRMIZI),
    (1913.06, "Bâb-ı Âli\nBaskını", 1, 2.0, "center", SARI),
    (1913.41, "Londra\nAntlaşması", -1, 2.2, "center", KIRMIZI),
    (1913.55, "II. Balkan\nSavaşı", 1, 0.8, "left", MAVI),
]
for t, ad, yon, h, ha, renk in olaylar:
    ax.plot([t, t], [0, h * yon], color=SOLUK, lw=1)
    ax.plot(t, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=5)
    ax.text(t, (h + 0.1) * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=renk, fontweight="bold")
kaydet(fig, __file__)
