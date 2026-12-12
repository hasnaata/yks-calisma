import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# 8-9. yüzyılda çeviri yapılan okulların bulunduğu kentler (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 4.2)
harita(ax, 33.5, 51.5, 29.8, 39.2, akarsular=True)
yer(ax, 36.16, 36.20, "Antakya", dx=-6, dy=-3, boyut=12)
yer(ax, 38.79, 37.16, "Urfa", dx=-5, dy=4, boyut=12)
yer(ax, 39.03, 36.87, "Harran", dx=4, dy=-5, boyut=12)
yer(ax, 41.21, 37.07, "Nusaybin", dx=5, dy=4, boyut=12)
yer(ax, 44.36, 33.31, "Bağdat\nBeytü'l-Hikme", dx=-6, dy=-3, renk=MAVI, boyut=12)
yer(ax, 48.50, 32.30, "Cundişapur", dx=-5, dy=-6, boyut=12)
yazi(ax, 34.6, 34.2, "Akdeniz", egik=True, boyut=11)
yazi(ax, 50.0, 30.4, "Basra\nKörfezi", egik=True, boyut=10)
kaydet(fig, __file__)
