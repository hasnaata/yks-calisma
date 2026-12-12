import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de ham maddeye ya da pazara bağlı başlıca sanayi tesislerinden örnekler
fig, ax = sekil(6.5, 3.5)
turkiye(ax)
yer(ax, 31.42, 41.28, "Ereğli: demir-çelik", dx=0, dy=7, boyut=10)
yer(ax, 29.82, 40.72, "Gölcük: tersane", dx=-6, dy=5, boyut=10)
yer(ax, 29.06, 40.19, "Bursa: otomotiv", dx=-6, dy=-6, boyut=10)
yer(ax, 30.52, 39.29, "Kırka: bor", dx=6, dy=-2, boyut=10)
yer(ax, 31.85, 37.42, "Seydişehir: alüminyum", dx=0, dy=-8, boyut=10)
yer(ax, 40.52, 41.02, "Rize: çay", dx=-6, dy=6, boyut=10)
yer(ax, 41.13, 37.88, "Batman: rafineri", dx=0, dy=-8, boyut=10)
yer(ax, 39.67, 38.39, "Elazığ: bakır", dx=0, dy=7, boyut=10)
yazi(ax, 35.5, 42.3, "Karadeniz", egik=True, boyut=11)
yazi(ax, 33.5, 35.4, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
