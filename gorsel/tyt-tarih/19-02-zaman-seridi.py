import sys; sys.path.insert(0, "tools")
from cizim import *

# 1923-1935 arası inkılaplar (ölçekli: yıl düzeyinde). Renk = alan.
fig, ax = sekil(6.4, 5.2)
ax.set_xlim(1922.3, 1935.9); ax.set_ylim(-4.6, 4.6); ax.axis("off")
ax.add_patch(patches.Rectangle((1922.6, -0.1), 13.1, 0.2, color=CIZGI, lw=0))
for y in (1923, 1925, 1927, 1929, 1931, 1933, 1935):
    ax.plot([y, y], [-0.22, 0.22], color=SOLUK, lw=1)
    ax.text(y, -0.32 if y % 4 == 3 else 0.32, str(y), ha="center",
            va="top" if y % 4 == 3 else "bottom", fontsize=9, color=SOLUK)
olaylar = [  # (zaman, metin, yön, yükseklik, renk)
    (1923.15, "İzmir İktisat\nKongresi", -1, 1.0, SARI),
    (1924.17, "Tevhid-i\nTedrisat", 1, 1.0, MAVI),
    (1925.9, "Şapka Kanunu,\ntekkeler, takvim", -1, 2.6, YESIL),
    (1928.3, "Uluslararası\nrakamlar", 1, 2.4, YESIL),
    (1928.83, "Harf\nİnkılabı", -1, 1.0, MAVI),
    (1930.5, "Belediye\nseçim hakkı", 1, 1.0, KIRMIZI),
    (1931.28, "Türk Tarih\nKurumu", -1, 2.6, MAVI),
    (1932.53, "Türk Dil\nKurumu", 1, 2.6, MAVI),
    (1933.5, "Üniversite\nReformu", -1, 1.0, MAVI),
    (1934.47, "Soyadı\nKanunu", 1, 1.0, YESIL),
    (1934.92, "Milletvekili\nseçim hakkı", -1, 2.6, KIRMIZI),
]
for t, ad, yon, h, renk in olaylar:
    ax.plot([t, t], [0, h * yon], color=SOLUK, lw=1)
    ax.plot(t, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=5)
    ax.text(t, (h + 0.1) * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=9.5, color=renk, fontweight="bold")
# Açıklama
for i, (ad, renk) in enumerate([("Eğitim ve kültür", MAVI), ("Toplumsal hayat", YESIL), ("Kadın hakları", KIRMIZI), ("Ekonomi", SARI)]):
    x = 1922.6 + i * 3.35
    ax.plot(x, 4.35, "o", color=renk, markersize=8)
    ax.text(x + 0.3, 4.35, ad, va="center", fontsize=9, color=YAZI)
kaydet(fig, __file__)
