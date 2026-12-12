import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Ege Göçleri: Yunanistan ve Ege adalarından Anadolu'ya, Doğu Akdeniz kıyısından Mısır'a (sınır çizilmez)
fig, ax = sekil(6.5, 4.6)
harita(ax, 19.5, 40.0, 28.5, 42.5)
ok(ax, (21.8, 39.6), (27.0, 38.6), egri=-0.2)
ok(ax, (24.5, 41.2), (29.5, 40.3), egri=-0.2)
ok(ax, (25.5, 35.6), (35.0, 35.9), egri=0.12)
ok(ax, (35.2, 34.6), (32.4, 31.5), egri=0.2)
yer(ax, 34.62, 40.02, "Hattuşaş (yıkıldı)", dx=0, dy=8)
yer(ax, 31.25, 29.85, "Mısır (kendini korudu)", dx=6, dy=-6)
yazi(ax, 22.0, 41.6, "Balkanlar", boyut=11)
yazi(ax, 25.0, 37.3, "Ege\nDenizi", egik=True, boyut=10)
yazi(ax, 29.0, 32.9, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
