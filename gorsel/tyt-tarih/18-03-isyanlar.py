import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# TBMM'ye karşı başlıca ayaklanmalar (1920-1921), çıkış nedenine göre renkli. Devlet sınırı çizilmez.
fig, ax = sekil(6.5, 4.4)
harita(ax, 25.8, 41.5, 36.3, 42.2)
isyan = [  # (boylam, enlem, ad, dx, dy, renk)
    (27.65, 40.10, "Anzavur", -6, -8, YESIL),
    (31.16, 40.84, "Düzce-Bolu", 5, 5, SARI),
    (34.80, 39.82, "Yozgat", -5, -9, SARI),
    (38.00, 39.90, "Koçgiri", 5, 5, SARI),
    (32.49, 37.87, "Konya", 5, -8, SARI),
    (36.33, 41.29, "Pontus", 5, 5, KIRMIZI),
    (29.98, 39.42, "Çerkez Ethem", -6, -9, MAVI),
    (29.09, 37.78, "Demirci Mehmet Efe", 5, 6, MAVI),
]
for b, e, ad, dx, dy, renk in isyan:
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=renk, boyut=11)
from matplotlib.lines import Line2D
gosterge = [Line2D([], [], marker="o", ls="", color=r, markersize=8, label=t) for r, t in [
    (KIRMIZI, "Azınlık (İtilaf destekli)"), (YESIL, "İstanbul Hükûmeti yanlısı"),
    (SARI, "İstanbul ve İtilaf kışkırtması"), (MAVI, "Düzenli orduya katılmayanlar")]]
ax.legend(handles=gosterge, loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2, fontsize=10.5, frameon=False, handletextpad=0.2, columnspacing=0.8)
yazi(ax, 33.5, 41.9, "Karadeniz", egik=True, boyut=11)
kaydet(fig, __file__)
