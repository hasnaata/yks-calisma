import sys; sys.path.insert(0, "tools")
from cizim import *

# Anlatım teknikleri: gösterme ve anlatma, iki sütun
fig, ax = sekil(6.0, 3.9)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
def baslik(x, ad, alt, renk, acik):
    ax.add_patch(patches.FancyBboxPatch((x, 8.1), 4.4, 1.6, boxstyle="round,pad=0.05,rounding_size=0.3", fc=renk, ec=renk))
    ax.text(x + 2.2, 9.15, ad, ha="center", va="center", color="white", fontsize=13, fontweight="bold")
    ax.text(x + 2.2, 8.5, alt, ha="center", va="center", color="white", fontsize=10.5)
def kutu(x, y, ad, renk, acik):
    ax.add_patch(patches.FancyBboxPatch((x + 0.3, y - 0.55), 3.8, 1.1, boxstyle="round,pad=0.03,rounding_size=0.2", fc=acik, ec=renk, lw=1))
    ax.text(x + 2.2, y, ad, ha="center", va="center", fontsize=12, color=YAZI)
baslik(0.2, "Gösterme", "anlatıcı araya girmez", YESIL, YESIL_ACIK)
baslik(5.4, "Anlatma", "anlatıcı araya girer", MAVI, MAVI_ACIK)
for i, ad in enumerate(["Diyalog", "İç konuşma", "Bilinç akışı"]):
    kutu(0.2, 7.0 - i * 1.45, ad, YESIL, YESIL_ACIK)
for i, ad in enumerate(["Kişi tanıtımı", "Olay anlatımı", "Geriye dönüş", "İç çözümleme", "Özetleme"]):
    kutu(5.4, 7.0 - i * 1.45, ad, MAVI, MAVI_ACIK)
kaydet(fig, __file__)
