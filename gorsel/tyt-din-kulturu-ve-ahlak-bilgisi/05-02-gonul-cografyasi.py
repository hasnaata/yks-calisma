import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# İslam medeniyetinin izlerini taşıyan bölgelerden birer şehir (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 3.6)
harita(ax, -10, 82, 12, 49)
yer(ax, -4.78, 37.88, "Kurtuba", dx=0, dy=6)
yer(ax, 31.24, 30.04, "Kahire", dx=-5, dy=-4)
yer(ax, 39.83, 21.42, "Mekke", dx=5, dy=-4)
yer(ax, 35.23, 31.78, "Kudüs", dx=-5, dy=0)
yer(ax, 44.36, 33.31, "Bağdat", dx=5, dy=-4)
yer(ax, 32.49, 37.87, "Konya", dx=-5, dy=4)
yer(ax, 17.81, 43.34, "Mostar", dx=5, dy=4)
yer(ax, 64.42, 39.77, "Buhara", dx=0, dy=6)
yer(ax, 78.01, 27.18, "Agra", dx=-5, dy=-4)
yazi(ax, 18, 35.3, "Akdeniz", egik=True, boyut=11)
yazi(ax, 62, 17.5, "Hint\nOkyanusu", egik=True, boyut=11)
kaydet(fig, __file__)
