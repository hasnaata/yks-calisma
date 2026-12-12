import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# 13. yüzyılın sonunda Anadolu ve çevresindeki devletler: yalnızca adlar ve merkezler (sınır çizilmez)
fig, ax = sekil(6.5, 4.4)
harita(ax, 19, 55, 27, 50)
yer(ax, 28.98, 41.01, "İstanbul", dx=-5, dy=4)
yer(ax, 39.72, 41.00, "Trabzon", dx=0, dy=6)
yer(ax, 46.29, 38.08, "Tebriz", dx=6, dy=0)
yer(ax, 31.24, 30.04, "Kahire", dx=-6, dy=0)
yazi(ax, 23.5, 43.3, "BİZANS", renk=MAVI, boyut=12)
yazi(ax, 32.8, 38.6, "TÜRK\nBEYLİKLERİ", renk=KIRMIZI, boyut=11)
yazi(ax, 50.5, 35.0, "İLHANLI", renk=SARI, boyut=12)
yazi(ax, 37.0, 31.0, "MEMLÛK", renk=YESIL, boyut=12)
yazi(ax, 44.0, 47.8, "ALTIN ORDA", renk=SOLUK, boyut=12)
yazi(ax, 34.5, 43.6, "Karadeniz", egik=True, boyut=11)
yazi(ax, 26.5, 34.0, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
