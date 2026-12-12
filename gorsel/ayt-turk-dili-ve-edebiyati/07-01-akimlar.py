import sys; sys.path.insert(0, "tools")
from cizim import *

# Divan şiirinde akımların görüldüğü yüzyıllar (yaklaşık)
fig, ax = sekil(6.4, 4.0)
ax.set_xlim(1395, 1905); ax.set_ylim(-0.9, 4.0); ax.axis("off")
akimlar = [
    ("Türkî-i basit", 1450, 1600, YESIL, YESIL_ACIK, "Visali, Nazmi, Mahremi"),
    ("Hikemî şiir", 1600, 1700, SARI, SARI_ACIK, "Nabi, Koca Ragıp Paşa"),
    ("Sebk-i hindi", 1600, 1800, KIRMIZI, KIRMIZI_ACIK, "Naili, Neşati, Şeyh Galip"),
    ("Mahallîleşme", 1700, 1830, MAVI, MAVI_ACIK, "Nedim, Enderunlu Vasıf"),
]
for i, (ad, b, s, renk, acik, temsil) in enumerate(akimlar):
    y = 3.45 - i * 1.0
    ax.add_patch(patches.Rectangle((b, y - 0.2), s - b, 0.4, facecolor=acik, edgecolor=renk, lw=1.4))
    ax.text(b + 5, y, ad, ha="left", va="center", fontsize=11, fontweight="bold", color=renk)
    ax.text(b + 2, y - 0.3, temsil, ha="left", va="top", fontsize=9.5, color=YAZI)
for yy, etiket in [(1400, "15. yy"), (1500, "16. yy"), (1600, "17. yy"), (1700, "18. yy"), (1800, "19. yy")]:
    ax.text(yy + 50, -0.6, etiket, ha="center", va="center", fontsize=11, color=SOLUK)
for yy in (1400, 1500, 1600, 1700, 1800, 1900):
    ax.plot([yy, yy], [-0.3, 3.8], color=CIZGI, lw=0.8, zorder=0)
ax.plot([1400, 1900], [-0.3, -0.3], color=SOLUK, lw=1.2)
kaydet(fig, __file__)
