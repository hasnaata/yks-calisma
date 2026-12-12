import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de başlıca maden ve enerji kaynaklarının çıkarıldığı yerlerden örnekler
fig, ax = sekil(6.5, 3.5)
turkiye(ax)
yer(ax, 31.8, 41.45, "Zonguldak: taş kömürü", dx=0, dy=7, boyut=10)
yer(ax, 41.95, 41.2, "Murgul: bakır", dx=-6, dy=6, boyut=10)
yer(ax, 38.0, 39.4, "Divriği: demir", dx=0, dy=7, boyut=10)
yer(ax, 39.3, 38.65, "Guleman: krom", dx=6, dy=-3, boyut=10)
yer(ax, 41.15, 37.85, "Batman: petrol", dx=0, dy=-8, boyut=10)
yer(ax, 37.2, 38.2, "Elbistan: linyit", dx=-6, dy=-6, boyut=10)
yer(ax, 31.85, 37.4, "Seydişehir: boksit", dx=0, dy=-8, boyut=10)
yer(ax, 30.5, 39.3, "Kırka: bor", dx=-6, dy=0, boyut=10)
yazi(ax, 37.3, 42.3, "Karadeniz", egik=True, boyut=11)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
