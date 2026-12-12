import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Her iklim tipinin tipik görüldüğü bir yer (numaralı), altta açıklama.
fig, ax = sekil(6.5, 3.1)
harita(ax, -170, 180, -58, 84)
enlem(ax, 0); enlem(ax, 23.45); enlem(ax, -23.45)
yerler = [
    (1, -62, -4, "Ekvatoral (Amazon)"), (2, 20, -1, "Ekvatoral (Kongo)"),
    (3, -2, 12, "Savan (Batı Afrika)"), (4, 76, 14, "Muson (Hindistan)"),
    (5, 13, 25, "Çöl (Sahra)"), (6, -119, 35, "Akdeniz (Kaliforniya)"),
    (7, 0, 52, "Okyanusal (Batı Avrupa)"), (8, 68, 47, "Step (Orta Asya)"),
    (9, 115, 60, "Sert karasal (Sibirya)"), (10, -100, 66, "Tundra (Kanada'nın kuzeyi)"),
    (11, -41, 74, "Kutup (Grönland içi)"), (12, 90, 34, "Yüksek dağ (Himalaya)"),
]
for n, b, e, _ in yerler: numara(ax, b, e, str(n))
for i, (n, _, _, ad) in enumerate(yerler):
    sutun, satir = i % 2, i // 2
    fig.text(0.06 + 0.48 * sutun, 0.04 - 0.065 * satir, f"{n}. {ad}", fontsize=11, color=YAZI, ha="left", va="top")
kaydet(fig, __file__)
