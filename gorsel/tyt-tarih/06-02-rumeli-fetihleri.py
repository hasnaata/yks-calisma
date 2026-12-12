import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Rumeli'ye geçiş ve Balkanlardaki büyük savaşlar (bugünkü sınırlar yok; yalnızca yerler ve geçiş oku)
fig, ax = sekil(6.5, 4.6)
harita(ax, 19.5, 31.0, 38.8, 44.6)
yer(ax, 29.06, 40.19, "Bursa", dx=0, dy=-8)
yer(ax, 27.88, 39.65, "Balıkesir (Karesi)", dx=0, dy=-8)
yer(ax, 26.75, 40.45, "Çimpe (1353)", dx=-6, dy=-6)
yer(ax, 28.97, 41.01, "İstanbul", dx=0, dy=7)
yer(ax, 26.4, 41.75, "Sırpsındığı (1364)", dx=-6, dy=2)
yer(ax, 21.1, 42.65, "Kosova\n(1389, 1448)", dx=0, dy=-8)
yer(ax, 24.9, 43.7, "Niğbolu (1396)", dx=0, dy=7)
yer(ax, 27.92, 43.21, "Varna (1444)", dx=-6, dy=-6)
ok(ax, (27.85, 39.8), (26.85, 40.38), egri=-0.3)
yazi(ax, 29.9, 42.7, "Karadeniz", egik=True)
yazi(ax, 24.9, 39.4, "Ege Denizi", egik=True)
kaydet(fig, __file__)
