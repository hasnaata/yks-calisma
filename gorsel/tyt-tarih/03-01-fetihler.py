import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Dört Halife Dönemi fetihleri: savaş yerleri ve fetih yönleri (devlet sınırı çizilmez).
fig, ax = sekil(6.4, 4.6)
harita(ax, 22, 62, 20, 42)
yer(ax, 39.61, 24.47, "Medine", dx=-6, dy=-4)
yer(ax, 35.85, 32.8, "Yermük (636)", dx=-6, dy=4, renk=YESIL)
yer(ax, 44.4, 31.4, "Kadisiye (636)", dx=6, dy=-6, renk=YESIL)
yer(ax, 48.4, 34.2, "Nihavend (642)", dx=-6, dy=8, renk=YESIL)
yer(ax, 33.2, 35.0, "Kıbrıs", dx=-6, dy=6, renk=MAVI)
ok(ax, (39.5, 25.5), (36.5, 31.5), egri=-0.2)
ok(ax, (40.5, 25.5), (44, 30.5), egri=0.15)
ok(ax, (46.5, 31.8), (57, 35.5), egri=0.1)
ok(ax, (38.5, 24.5), (31.5, 29.5), egri=0.25)
yazi(ax, 29.5, 27.0, "Mısır", boyut=12)
yazi(ax, 58, 38.5, "Horasan", boyut=12)
yazi(ax, 33, 39.0, "Doğu Roma", renk=MAVI, boyut=11)
kaydet(fig, __file__)
