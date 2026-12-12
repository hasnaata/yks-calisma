import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Mehmet Ali Paşa sorunu ve Boğazlar: yerler ve yönler. Devlet sınırı çizilmez.
fig, ax = sekil(6.5, 5.2)
harita(ax, 22, 42, 28.5, 47)
yer(ax, 31.24, 30.04, "Kahire", dx=6, dy=-10, renk=KIRMIZI)
yer(ax, 37.84, 37.02, "Nizip (1839)", dx=6, dy=4, renk=KIRMIZI)
yer(ax, 28.97, 41.01, "İstanbul", dx=6, dy=-16, renk=MAVI)
yer(ax, 26.40, 40.15, "Çanakkale", dx=-4, dy=-16)
yer(ax, 33.52, 44.60, "Kırım", dx=6, dy=4)
ok(ax, (31.6, 30.6), (37.4, 36.6), renk=KIRMIZI, egri=-0.25)
ok(ax, (33.3, 44.2), (29.4, 41.5), renk=MAVI, egri=0.2)
yazi(ax, 33.9, 31.9, "Mısır ordusu", renk=KIRMIZI, boyut=11)
yazi(ax, 36.2, 43.4, "Karadeniz\nRus donanması (1833)", renk=MAVI, boyut=11)
yazi(ax, 25.0, 37.4, "Ege\nDenizi", egik=True, boyut=11)
yazi(ax, 27.5, 33.5, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
