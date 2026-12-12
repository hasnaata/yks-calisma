import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Kanuni dönemi Osmanlı-Safevi ilişkileri: sefer ve antlaşma yerleri (sınır çizilmez)
fig, ax = sekil(6.5, 3.9)
harita(ax, 27, 52, 29.5, 43.5)
yer(ax, 28.97, 41.01, "İstanbul", dx=5, dy=4)
yer(ax, 35.83, 40.65, "Amasya", dx=0, dy=7)
yer(ax, 46.29, 38.08, "Tebriz", dx=6, dy=-2)
yer(ax, 45.41, 39.21, "Nahçıvan", dx=-5, dy=5)
yer(ax, 44.37, 33.31, "Bağdat", dx=-6, dy=-3)
yazi(ax, 34.5, 42.6, "Karadeniz", egik=True, boyut=11)
yazi(ax, 50.6, 40.6, "Hazar\nDenizi", egik=True, boyut=10)
yazi(ax, 31.0, 34.0, "Akdeniz", egik=True, boyut=11)
yazi(ax, 50.5, 30.2, "Basra\nKörfezi", egik=True, boyut=10)
kaydet(fig, __file__)
