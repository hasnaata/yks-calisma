import sys; sys.path.insert(0, "tools")
from cizim import *

# Dinî-tasavvufi halk edebiyatının temsilcileri, yüzyıllara göre (13-18. yüzyıl)
fig, ax = sekil(6.4, 5.0)
ax.set_xlim(0, 10); ax.set_ylim(-0.7, 4.3); ax.axis("off")
satirlar = [
    ("13. yüzyıl", ["Yunus Emre", "Hacı Bektaş Veli"]),
    ("14. yüzyıl", ["Kaygusuz Abdal"]),
    ("15. yüzyıl", ["Hacı Bayram Veli", "Eşrefoğlu Rûmî"]),
    ("16. yüzyıl", ["Pir Sultan Abdal", "Aziz Mahmut Hüdâyî"]),
    ("17. yüzyıl", ["Niyâzî-i Mısrî"]),
    ("18. yüzyıl", ["Erzurumlu İbrahim Hakkı"]),
]
y = 4.2
for i, (yy, adlar) in enumerate(satirlar):
    satir_sayisi = (len(adlar) + 1) // 2
    yuk = 0.42 * satir_sayisi + 0.25
    ax.add_patch(patches.FancyBboxPatch((0.05, y - yuk), 2.3, yuk, boxstyle="round,pad=0.02,rounding_size=0.08",
                                        fc=MAVI, ec=MAVI))
    ax.text(1.2, y - yuk / 2, yy, ha="center", va="center", color="white", fontsize=13, fontweight="bold")
    ax.add_patch(patches.FancyBboxPatch((2.55, y - yuk), 7.4, yuk, boxstyle="round,pad=0.02,rounding_size=0.08",
                                        fc=MAVI_ACIK, ec=MAVI, lw=1))
    for j, ad in enumerate(adlar):
        sx = 2.8 + (j % 2) * 3.4; sy = y - 0.33 - (j // 2) * 0.42
        ax.text(sx, sy, ad, ha="left", va="center", fontsize=12.5)
    y -= yuk + 0.15
kaydet(fig, __file__)
