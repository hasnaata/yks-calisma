import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Son 40 yılda çok göç alan iller (yeşil) ve yoğun göç veren iller (kırmızı, adsız).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
veren = ((43.05, 39.72), (43.10, 40.60), (41.49, 38.75), (42.11, 38.40), (40.50, 38.88), (43.74, 37.58), (40.74, 37.31), (39.55, 39.11))
for b, e in veren:
    yer(ax, b, e, "", renk=KIRMIZI)
for b, e, ad, dx, dy in ((28.98, 41.01, "İstanbul", -4, 6), (29.92, 40.77, "Kocaeli", 6, 3), (29.06, 40.19, "Bursa", -4, -6),
                         (27.14, 38.42, "İzmir", 6, -3), (32.85, 39.93, "Ankara", 6, 4), (30.70, 36.89, "Antalya", -5, -7),
                         (34.63, 36.80, "Mersin", 2, -7)):
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=YESIL, boyut=11)
ok(ax, (41.0, 39.4), (34.0, 39.7), egri=0.1)
ok(ax, (40.6, 38.2), (36.0, 37.2), egri=-0.1)
ok(ax, (41.5, 40.3), (31.0, 40.7), egri=0.15)
yazi(ax, 34.5, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
