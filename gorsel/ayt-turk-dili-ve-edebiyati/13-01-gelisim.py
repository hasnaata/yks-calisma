import sys; sys.path.insert(0, "tools")
from cizim import *

# Türk hikâyesinin gelişimi: dönemler ve öne çıkan adlar (sıralı şerit, yıllar verilmez)
donemler = [("Tanzimat", "Ahmet Mithat: Letâif-i Rivâyât\nSami Paşazade Sezai: Küçük Şeyler", SARI, SARI_ACIK),
            ("Servetifünun", "Halit Ziya Uşaklıgil:\nBatılı örneklere tam yaklaşma", KIRMIZI, KIRMIZI_ACIK),
            ("Millî Edebiyat", "Ömer Seyfettin; ardından Halide Edip,\nReşat Nuri, Refik Halit", YESIL, YESIL_ACIK),
            ("Cumhuriyet", "Sait Faik, Memduh Şevket Esendal,\nSabahattin Ali, Haldun Taner...", MAVI, MAVI_ACIK)]
fig, ax = sekil(6.4, 4.6)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
ax.add_patch(patches.FancyBboxPatch((0.1, 8.75), 9.8, 1.0, boxstyle="round,pad=0.03,rounding_size=0.2", fc="#f1efea", ec=CIZGI))
ax.text(5, 9.25, "Öncesi: halk hikâyeleri ve mesneviler", ha="center", va="center", fontsize=11.5, color=SOLUK)
for i, (ad, aciklama, renk, acik) in enumerate(donemler):
    y = 7.6 - i * 2.05
    ax.add_patch(patches.FancyBboxPatch((0.1, y - 0.75), 3.0, 1.5, boxstyle="round,pad=0.03,rounding_size=0.2", fc=renk, ec=renk))
    ax.text(1.6, y, ad, ha="center", va="center", fontsize=12, color="white", fontweight="bold")
    ax.add_patch(patches.FancyBboxPatch((3.3, y - 0.75), 6.6, 1.5, boxstyle="round,pad=0.03,rounding_size=0.2", fc=acik, ec=renk, lw=1))
    ax.text(3.5, y, aciklama, ha="left", va="center", fontsize=11, color=YAZI, linespacing=1.35)
    if i < len(donemler) - 1:
        ax.annotate("", (1.6, y - 1.25), (1.6, y - 0.8), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.2))
kaydet(fig, __file__)
