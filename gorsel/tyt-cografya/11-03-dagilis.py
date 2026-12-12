import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Sık nüfuslu merkezler (yeşil nokta) ve seyrek nüfuslu yöreler (kırmızı numara).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad, dx, dy in ((28.98, 41.01, "İstanbul", 6, 5), (27.14, 38.42, "İzmir", 6, -3), (32.85, 39.93, "Ankara", 6, 4),
                         (30.70, 36.89, "Antalya", 5, 5), (35.32, 37.00, "Adana", 5, -6), (37.38, 37.07, "Gaziantep", 6, 4),
                         (39.72, 41.00, "Trabzon", 6, 4)):
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=YESIL, boyut=11)
for b, e, ad in ((27.35, 41.70, "1"), (28.40, 37.15, "2"), (33.10, 36.55, "3"), (33.45, 38.75, "4"),
                 (41.80, 40.40, "5"), (43.75, 37.55, "6")):
    numara(ax, b, e, ad, renk=KIRMIZI)
yazi(ax, 34.5, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
