import sys; sys.path.insert(0, "tools")
from cizim import *

# Âşıkları kullandıkları ölçüye göre iki gruba ayıran kart
fig, ax = sekil(6.4, 3.9)
ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
gruplar = [
    (0.1, "Yalnızca hece", "sade dil, aruz yok", YESIL, YESIL_ACIK,
     ["Köroğlu", "Karacaoğlan", "Kayıkçı Kul Mustafa", "Ercişli Emrah", "Dadaloğlu"]),
    (5.1, "Hece ve aruz", "aruzla da şiir söyledi", SARI, SARI_ACIK,
     ["Âşık Ömer", "Gevherî", "Dertli", "Erzurumlu Emrah", "Seyrânî", "Bayburtlu Zihnî", "Sümmanî", "Ruhsatî"]),
]
for x, baslik, alt, koyu, acik, adlar in gruplar:
    ax.add_patch(patches.FancyBboxPatch((x, 0.1), 4.8, 6.0, boxstyle="round,pad=0.02,rounding_size=0.12",
                                        fc=acik, ec=koyu, lw=1.4))
    ax.text(x + 2.4, 5.6, baslik, ha="center", va="center", fontsize=14, fontweight="bold", color=koyu)
    ax.text(x + 2.4, 5.1, alt, ha="center", va="center", fontsize=10.5, color=SOLUK)
    for i, ad in enumerate(adlar):
        ax.text(x + 2.4, 4.45 - i * 0.53, ad, ha="center", va="center", fontsize=12.5)
kaydet(fig, __file__)
