import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Arap-İsrail savaşları ve Irak-İran Savaşı ile ilgili yerler (sınır çizilmez, yalnızca noktalar)
fig, ax = sekil(6.5, 4.4)
harita(ax, 29, 52, 26.5, 37.5)
yer(ax, 32.35, 30.6, "Süveyş Kanalı", dx=-6, dy=-8, renk=MAVI, boyut=11)
yer(ax, 33.8, 29.0, "Sina", dx=6, dy=-6, renk=KIRMIZI, boyut=11)
yer(ax, 34.45, 31.5, "Gazze", dx=-6, dy=4, renk=KIRMIZI, boyut=11)
yer(ax, 35.23, 31.78, "Kudüs", dx=6, dy=-8, renk=KIRMIZI, boyut=11)
yer(ax, 35.75, 33.0, "Golan", dx=6, dy=4, renk=KIRMIZI, boyut=11)
yer(ax, 48.3, 30.4, "Şattülarap", dx=-6, dy=-8, renk=SARI, boyut=11)
yer(ax, 48.7, 31.3, "Hûzistan", dx=-8, dy=4, renk=SARI, boyut=11)
yazi(ax, 31.5, 33.6, "Akdeniz", egik=True, boyut=11)
yazi(ax, 50.5, 27.5, "Basra\nKörfezi", egik=True, boyut=10)
kaydet(fig, __file__)
