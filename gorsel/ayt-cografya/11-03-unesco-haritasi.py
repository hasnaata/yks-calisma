import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.4)
turkiye(ax)
B = 11
yer(ax, 28.98, 41.01, "İstanbul", dx=-5, dy=5, boyut=B)
yer(ax, 32.69, 41.25, "Safranbolu", dx=0, dy=6, boyut=B)
yer(ax, 34.62, 40.02, "Hattuşa", dx=5, dy=4, boyut=B)
yer(ax, 34.83, 38.64, "Göreme", dx=5, dy=-5, boyut=B)
yer(ax, 32.83, 37.67, "Çatalhöyük", dx=4, dy=-6, boyut=B)
yer(ax, 27.34, 37.94, "Efes", dx=-5, dy=0, boyut=B)
yer(ax, 29.12, 37.92, "Pamukkale", dx=4, dy=5, boyut=B)
yer(ax, 38.12, 39.37, "Divriği", dx=5, dy=4, boyut=B)
yer(ax, 38.74, 37.98, "Nemrut Dağı", dx=5, dy=4, boyut=B)
yer(ax, 38.92, 37.22, "Göbeklitepe", dx=5, dy=-6, boyut=B)
yer(ax, 43.57, 40.51, "Ani", dx=-5, dy=4, boyut=B)
yazi(ax, 34.5, 42.6, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.2, "Akdeniz", egik=True)
kaydet(fig, __file__)
