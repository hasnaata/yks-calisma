import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# 15 Mayıs 1919: Yunan ordusunun İzmir'e çıkışı. Devlet sınırı çizilmez; yalnızca şehirler ve çıkarma oku.
fig, ax = sekil(6.5, 4.4)
harita(ax, 21.5, 31.5, 36.0, 42.2)
yer(ax, 23.73, 37.98, "Atina", dx=-10, dy=-16)
yer(ax, 27.14, 38.42, "İzmir", dx=6, dy=-14, renk=KIRMIZI)
yer(ax, 28.97, 41.01, "İstanbul", dx=4, dy=4)
ok(ax, (24.0, 38.1), (26.95, 38.4), egri=-0.25)
yazi(ax, 25.4, 39.05, "Yunan çıkarması\n15 Mayıs 1919", renk=KIRMIZI, boyut=11)
yazi(ax, 25.1, 36.9, "Ege\nDenizi", egik=True, boyut=11)
yazi(ax, 30.0, 39.5, "Anadolu", boyut=12)
kaydet(fig, __file__)
