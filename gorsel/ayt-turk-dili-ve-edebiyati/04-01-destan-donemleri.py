import sys; sys.path.insert(0, "tools")
from cizim import *

# İslamiyet öncesi Türk destanlarının dönemlere göre sırası (ölçeksiz; yalnızca sıra gösterilir)
donemler = [
    ("Altay-Yakut", ["Yaratılış"], MAVI, MAVI_ACIK),
    ("Saka", ["Alp Er Tunga", "Şu"], YESIL, YESIL_ACIK),
    ("Hun", ["Oğuz Kağan", "Attila"], SARI, SARI_ACIK),
    ("Kök Türk", ["Bozkurt", "Ergenekon"], KIRMIZI, KIRMIZI_ACIK),
    ("Uygur", ["Türeyiş", "Göç"], MAVI, MAVI_ACIK),
]
fig, ax = sekil(6.5, 2.6)
ax.set_xlim(-0.1, 5.1); ax.set_ylim(-1.95, 0.9); ax.axis("off")
ax.annotate("", xy=(5.08, 0), xytext=(-0.05, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for i, (ad, destanlar, koyu, acik) in enumerate(donemler):
    x = i + 0.5
    ax.add_patch(patches.FancyBboxPatch((x - 0.46, 0.18), 0.92, 0.6, boxstyle="round,pad=0.02",
                                        fc=koyu, ec=koyu))
    ax.text(x, 0.48, ad, ha="center", va="center", color="white", fontsize=9.5, fontweight="bold")
    ax.plot(x, 0, "o", color=YAZI, markersize=6, markeredgecolor="white")
    ax.add_patch(patches.FancyBboxPatch((x - 0.46, -0.25 - 0.62 * len(destanlar)), 0.92, 0.62 * len(destanlar) - 0.05,
                                        boxstyle="round,pad=0.02", fc=acik, ec=koyu, lw=1))
    for j, d in enumerate(destanlar):
        ax.text(x, -0.55 - 0.62 * j, d, ha="center", va="center", fontsize=9.5, color=YAZI)
ax.text(2.5, -1.75, "eskiden yeniye", ha="center", va="center", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
