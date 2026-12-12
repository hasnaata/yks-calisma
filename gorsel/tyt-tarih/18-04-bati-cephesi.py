import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Batı Cephesi'nde başlıca muharebe yerleri (devlet sınırı çizilmez)
fig, ax = sekil(6.5, 4.0)
harita(ax, 26.2, 34.0, 37.6, 41.2, akarsular=True)
yer(ax, 32.85, 39.93, "Ankara", dx=0, dy=6)
yer(ax, 30.15, 39.82, "İnönü", dx=-5, dy=4, renk=MAVI)
yer(ax, 30.52, 39.78, "Eskişehir", dx=5, dy=4)
yer(ax, 29.98, 39.42, "Kütahya", dx=-5, dy=-5)
yer(ax, 32.15, 39.58, "Sakarya", dx=0, dy=-7, renk=MAVI)
yer(ax, 30.45, 38.68, "Kocatepe", dx=5, dy=-5, renk=KIRMIZI)
yer(ax, 27.14, 38.42, "İzmir", dx=-5, dy=-5)
ok(ax, (30.3, 38.6), (27.4, 38.45), renk=KIRMIZI, egri=-0.15)
yazi(ax, 28.1, 40.72, "Marmara", egik=True, boyut=10)
kaydet(fig, __file__)
