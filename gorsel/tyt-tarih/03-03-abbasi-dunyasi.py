import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Abbasi döneminin önemli merkezleri (bugünkü sınırlar yok; devlet sınırı çizilmez)
fig, ax = sekil(6.5, 3.2)
harita(ax, -10, 76, 22, 46)
yer(ax, -4.78, 37.88, "Kurtuba", dy=-6)
yer(ax, 31.24, 30.04, "Kahire", dx=-5, dy=-6)
yer(ax, 35.23, 31.78, "Kudüs", dx=-5, dy=5)
yer(ax, 44.37, 33.31, "Bağdat", dx=6, dy=-6)
yer(ax, 43.88, 34.20, "Samarra", dx=-5, dy=5)
yer(ax, 58.80, 36.21, "Nişabur", dy=-6)
yer(ax, 72.24, 42.52, "Talas", dx=-5, dy=5)
yazi(ax, 18, 35.5, "Akdeniz", egik=True)
yazi(ax, 51, 41.5, "Hazar\nDenizi", egik=True, boyut=10)
kaydet(fig, __file__)
