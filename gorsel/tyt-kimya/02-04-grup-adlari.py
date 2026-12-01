import sys; sys.path.insert(0, "tools")
from cizim import *

# A gruplarının özel adları. B grupları tek blok (geçiş elementleri), altta iç geçiş şeridi.
# Ölçekli değildir: sütunlar okunabilsin diye A grupları geniş, B bloğu dar çizildi.
fig, ax = sekil(6.4, 5.4)
ax.set_xlim(-0.2, 12.4); ax.set_ylim(-9.9, 1.4); ax.set_aspect("equal"); ax.axis("off")

GRI, GRI_ACIK = "#636a76", "#eceae4"
# (x, üst periyot, ad, dolgu, kenar, harf, IUPAC)
sutunlar = [
    (0, 1, "ALKALİ METALLER", MAVI_ACIK, MAVI, "1A", "1"),
    (1, 2, "TOPRAK ALKALİ METALLER", MAVI_ACIK, MAVI, "2A", "2"),
    (6.2, 2, "TOPRAK METALLERİ", MAVI_ACIK, MAVI, "3A", "13"),
    (7.2, 2, "KARBON GRUBU", SARI_ACIK, SARI, "4A", "14"),
    (8.2, 2, "AZOT GRUBU", SARI_ACIK, SARI, "5A", "15"),
    (9.2, 2, "OKSİJEN GRUBU", SARI_ACIK, SARI, "6A", "16"),
    (10.2, 2, "HALOJENLER", YESIL_ACIK, YESIL, "7A", "17"),
    (11.2, 1, "SOY GAZLAR", KIRMIZI_ACIK, KIRMIZI, "8A", "18"),
]
for x, ust, ad, dolgu, kenar, harf, no in sutunlar:
    y0 = -7; h = 7 - (ust - 1)
    ax.add_patch(patches.Rectangle((x, y0), 0.94, h, facecolor=dolgu, edgecolor=kenar, lw=1))
    for k in range(1, h):
        ax.plot([x, x + 0.94], [y0 + k, y0 + k], color=kenar, lw=0.4, alpha=0.5)
    ax.text(x + 0.47, y0 + h / 2, ad, rotation=90, ha="center", va="center", fontsize=9.5 if len(ad) > 20 else 10.5,
            fontweight="bold", color=kenar)
    ax.text(x + 0.47, y0 + h + 0.45, harf, ha="center", va="bottom", fontsize=11, fontweight="bold", color=YAZI)
    ax.text(x + 0.47, y0 + h + 0.05, no, ha="center", va="bottom", fontsize=9, color=SOLUK)

# B blok: 4-7. periyot
ax.add_patch(patches.Rectangle((2.1, -7), 3.94, 4, facecolor=GRI_ACIK, edgecolor=GRI, lw=1))
ax.text(4.07, -4.4, "GEÇİŞ\nELEMENTLERİ", ha="center", va="center", fontsize=11, fontweight="bold", color=GRI)
ax.text(4.07, -5.7, "B grupları\n(3–12. gruplar)", ha="center", va="center", fontsize=9.5, color=GRI)

# iç geçiş
ax.add_patch(patches.Rectangle((2.1, -9.4), 8.04, 1.6, facecolor=GRI_ACIK, edgecolor=GRI, lw=1))
ax.text(6.12, -8.6, "İÇ GEÇİŞ ELEMENTLERİ\n(lantanitler ve aktinitler)", ha="center", va="center",
        fontsize=10, fontweight="bold", color=GRI)

kaydet(fig, __file__)
