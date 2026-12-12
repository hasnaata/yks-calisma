import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# İslamiyet'in doğduğu dönemde Arap Yarımadası ve çevresindeki güçler (sınır çizilmez; yalnızca yer ve bölge adı).
fig, ax = sekil(6.0, 5.2)
harita(ax, 25, 62, 10, 42)
yer(ax, 39.83, 21.42, "Mekke", dx=6, dy=-4)
yer(ax, 39.61, 24.47, "Medine", dx=-6, dy=4)
yer(ax, 28.97, 41.01, "İstanbul", dx=4, dy=-8)
yer(ax, 36.3, 33.5, "Şam", dx=6, dy=0)
yer(ax, 44.6, 33.1, "Medain", dx=6, dy=0)
yazi(ax, 33, 37.8, "Doğu Roma", renk=MAVI, boyut=12)
yazi(ax, 55, 31, "Sasaniler", renk=KIRMIZI, boyut=12)
yazi(ax, 38, 13.5, "Habeş\nKrallığı", renk=SARI, boyut=11)
yazi(ax, 47.5, 24.5, "Arap\nYarımadası", boyut=12)
yazi(ax, 39.6, 17.3, "Kızıldeniz", egik=True, boyut=10, aci=-55)
yazi(ax, 29.5, 34, "Akdeniz", egik=True, boyut=11)
yazi(ax, 50.8, 27.5, "Basra\nKörfezi", egik=True, boyut=9)
kaydet(fig, __file__)
