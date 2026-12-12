import sys; sys.path.insert(0, "tools")
from cizim import *

# Kişisel hayatı ve gezileri anlatan türlerde "ilk"ler: sıralı şerit
satirlar = [
    ("8. yy", "Göktürk Kitabeleri", "anı özelliği taşıyan bölümler", SOLUK, "#f1efea"),
    ("15. yy", "Ali Şir Nevai: Mecâlisü'n-Nefâis", "ilk şairler tezkiresi (biyografi)", YESIL, YESIL_ACIK),
    ("16. yy", "Babür Şah: Babürname", "anı türünün ilk örneği", KIRMIZI, KIRMIZI_ACIK),
    ("16. yy", "Seydi Ali Reis: Mir'âtü'l-Memâlik", "gezi yazısının ilk örneği", MAVI, MAVI_ACIK),
    ("1897", "Direktör Ali Bey: Seyahat Jurnali", "Batılı anlamda ilk günlük", SARI, SARI_ACIK),
    ("1950'ler", "Nurullah Ataç: günceler", "günce sözünü yerleştirir", SARI, SARI_ACIK),
]
fig, ax = sekil(6.4, 5.4)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 12)
ax.plot([1.0, 1.0], [0.6, 11.4], color=CIZGI, lw=2.5, zorder=0)
for i, (zaman, eser, not_, renk, acik) in enumerate(satirlar):
    y = 10.6 - i * 1.95
    ax.add_patch(patches.FancyBboxPatch((0.05, y - 0.38), 1.9, 0.76, boxstyle="round,pad=0.03,rounding_size=0.2", fc=renk, ec=renk))
    ax.text(1.0, y, zaman, ha="center", va="center", fontsize=11, color="white", fontweight="bold")
    ax.add_patch(patches.FancyBboxPatch((2.25, y - 0.8), 7.65, 1.6, boxstyle="round,pad=0.03,rounding_size=0.2", fc=acik, ec=renk, lw=1))
    ax.text(2.45, y + 0.3, eser, ha="left", va="center", fontsize=11.5, color=YAZI, fontweight="bold")
    ax.text(2.45, y - 0.36, not_, ha="left", va="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
