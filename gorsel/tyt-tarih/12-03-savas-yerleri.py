import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# 18. yüzyıl Osmanlı savaş ve antlaşma yerleri (sınır çizilmez; yalnızca nokta)
fig, ax = sekil(5.4, 4.6)
harita(ax, 17, 41, 36, 51)
yer(ax, 19.86, 45.25, "Petervaradin 1716", dx=6, dy=5)
yer(ax, 20.46, 44.82, "Belgrad 1739", dx=0, dy=-8)
yer(ax, 28.0, 47.0, "Prut 1711", dx=6, dy=2)
yer(ax, 34.55, 49.59, "Poltava 1709", dx=-6, dy=5)
yer(ax, 27.5, 44.0, "Küçük\nKaynarca 1774", dx=6, dy=-6)
yer(ax, 26.3, 38.3, "Çeşme 1770", dx=6, dy=-3)
yer(ax, 39.4, 47.1, "Azak", dx=-5, dy=5)
yazi(ax, 34.2, 45.3, "Kırım", boyut=11)
yazi(ax, 21.6, 37.3, "Mora", boyut=11)
yazi(ax, 36.3, 43.9, "Karadeniz", egik=True, boyut=11)
yazi(ax, 25.0, 36.5, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
