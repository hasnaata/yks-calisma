import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Anadolu'daki tarih öncesi yerleşim ve buluntu yerleri (bugünkü sınırlar yok; yalnızca nokta)
fig, ax = sekil(6.5, 3.6)
harita(ax, 25.5, 44.8, 35.4, 42.6)
yer(ax, 28.65, 41.05, "Yarımburgaz", dx=-4, dy=6)
yer(ax, 30.57, 37.07, "Karain", dx=-6, dy=3)
yer(ax, 30.55, 36.58, "Beldibi", dx=-6, dy=-5)
yer(ax, 32.82, 37.67, "Çatalhöyük", dx=5, dy=5)
yer(ax, 38.92, 37.22, "Göbeklitepe", dx=-6, dy=-6)
yer(ax, 39.80, 37.55, "Karacadağ", dx=6, dy=-6)
yer(ax, 39.73, 38.23, "Çayönü", dx=6, dy=2)
yer(ax, 38.30, 38.48, "Caferhöyük", dx=-6, dy=4)
yazi(ax, 34.5, 42.1, "Karadeniz", egik=True, boyut=11)
yazi(ax, 34.0, 35.9, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
