import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Osmanlı başkentleri: Bursa -> Edirne -> İstanbul; ilk medrese İznik'te
fig, ax = sekil(6.5, 3.9)
harita(ax, 25.0, 32.0, 38.8, 42.4)
yer(ax, 29.06, 40.19, "Bursa (1326)", dy=-14)
yer(ax, 26.56, 41.68, "Edirne", dy=10)
yer(ax, 28.98, 41.01, "İstanbul (1453)", dy=10)
yer(ax, 29.72, 40.43, "İznik", dy=10)
ok(ax, (28.85, 40.3), (26.75, 41.55), egri=-0.2)
ok(ax, (26.8, 41.6), (28.85, 41.05), egri=-0.2)
yazi(ax, 31.0, 41.9, "Karadeniz", egik=True)
yazi(ax, 28.45, 40.62, "Marmara", egik=True)
yazi(ax, 25.7, 39.3, "Ege Denizi", egik=True)
kaydet(fig, __file__)
