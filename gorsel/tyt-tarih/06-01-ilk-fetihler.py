import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Osmanlı Beyliği'nin ilk fetihleri: Söğüt'ten Marmara kıyısına (sınır çizilmez; noktalar yaklaşık konum)
fig, ax = sekil(6.5, 4.4)
harita(ax, 28.45, 30.95, 39.55, 41.25)
yer(ax, 30.18, 40.02, "Söğüt", dx=6, dy=0, renk=KIRMIZI)
yer(ax, 30.57, 39.73, "Karacahisar", dx=-6, dy=-4)
yer(ax, 29.98, 40.14, "Bilecik 1299", dx=6, dy=4)
yer(ax, 29.06, 40.19, "Bursa 1326", dx=0, dy=-7, renk=MAVI)
yer(ax, 29.13, 40.93, "Maltepe 1329", dx=0, dy=7)
yer(ax, 29.72, 40.43, "İznik 1331", dx=6, dy=2, renk=MAVI)
yer(ax, 29.92, 40.77, "İzmit 1337", dx=6, dy=2, renk=MAVI)
yazi(ax, 28.95, 40.62, "Marmara\nDenizi", egik=True, boyut=11)
ok(ax, (30.1, 39.98), (29.35, 40.05), renk=KIRMIZI, egri=-0.25)
kaydet(fig, __file__)
