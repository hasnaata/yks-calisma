import sys; sys.path.insert(0, "tools")
from cizim import *

# Mayıs 1919 - Mart 1920 (ölçekli: x = 1919 Ocak başından itibaren ay)
fig, ax = sekil(6.5, 4.6)
ax.set_xlim(3.6, 15.4); ax.set_ylim(-3.9, 3.9); ax.axis("off")
ax.add_patch(patches.Rectangle((4, -0.1), 11.2, 0.2, color=CIZGI, lw=0))
aylar = ["May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara", "Oca", "Şub", "Mar"]
for i, a in enumerate(aylar):
    ax.text(4.5 + i, -0.25, a, ha="center", va="top", fontsize=8.5, color=SOLUK)
ax.text(4.0, 0.3, "1919", ha="left", va="bottom", fontsize=9, color=SOLUK)
ax.text(12.0, 0.3, "1920", ha="left", va="bottom", fontsize=9, color=SOLUK)
ax.plot([12, 12], [-0.2, 0.2], color=SOLUK, lw=1)
olaylar = [  # (zaman, metin, yön, yükseklik, hizalama, renk)
    (4.58, "Samsun'a\nçıkış", 1, 1.0, "right", KIRMIZI),
    (4.87, "Havza\nGenelgesi", -1, 1.0, "center", MAVI),
    (5.70, "Amasya\nGenelgesi", 1, 2.3, "center", MAVI),
    (6.73, "Erzurum\nKongresi", -1, 2.3, "center", YESIL),
    (8.10, "Sivas\nKongresi", 1, 1.0, "center", YESIL),
    (9.70, "Amasya\nGörüşmeleri", -1, 1.0, "center", SARI),
    (11.85, "Ankara\nmerkez", 1, 2.3, "center", SARI),
    (12.9, "Misak-ı\nMillî", -1, 2.3, "center", KIRMIZI),
    (14.5, "İstanbul'un\nişgali", 1, 1.0, "center", KIRMIZI),
]
for t, ad, yon, h, ha, renk in olaylar:
    ax.plot([t, t], [0, h * yon], color=SOLUK, lw=1)
    ax.plot(t, 0, "o", color=renk, markersize=8, markeredgecolor="white", zorder=5)
    ax.text(t, (h + 0.1) * yon, ad, ha=ha, va="bottom" if yon > 0 else "top", fontsize=10, color=renk, fontweight="bold")
kaydet(fig, __file__)
