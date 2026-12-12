import sys; sys.path.insert(0, "tools")
from cizim import *

# İslami Türk edebiyatında dönemler ve eserler (yukarıdan aşağı, eskiden yeniye)
donemler = [
    ("Karahanlılar", "XI–XII. yüzyıl", ["Kutadgu Bilig (Yusuf Has Hacib)", "Atabetü'l-Hakayık (Edib Ahmed)", "Divan-ı Hikmet (Ahmed Yesevi)"], MAVI, MAVI_ACIK),
    ("Anadolu", "XIII–XIV. yüzyıl", ["Mesnevi (Mevlana)", "Şiir ve ilahiler (Yunus Emre)"], YESIL, YESIL_ACIK),
    ("Osmanlı", "XVI. yüzyıl", ["Su Kasidesi (Fuzuli)"], SARI, SARI_ACIK),
    ("Yakın dönem", "XX. yüzyıl", ["Safahat (Mehmet Akif Ersoy)"], KIRMIZI, KIRMIZI_ACIK),
]
fig, ax = sekil(6, 5.6)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0.3, 10.2)
y = 10
ax.annotate("", xy=(0.6, 0.4), xytext=(0.6, 10.1), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.6))
for ad, yuzyil, eserler, koyu, acik in donemler:
    h = 0.95 + 0.62 * len(eserler)
    ax.add_patch(patches.FancyBboxPatch((1.2, y - h), 8.5, h, boxstyle="round,pad=0.05", fc=acik, ec=koyu, lw=1.4))
    ax.plot(0.6, y - 0.45, "o", color=koyu, markersize=9)
    ax.text(1.45, y - 0.45, ad, fontsize=14, fontweight="bold", color=koyu, va="center")
    ax.text(9.5, y - 0.45, yuzyil, fontsize=12, color=SOLUK, va="center", ha="right")
    for i, e in enumerate(eserler):
        ax.text(1.65, y - 1.1 - 0.62 * i, "• " + e, fontsize=12.5, va="center")
    y -= h + 0.3
kaydet(fig, __file__)
