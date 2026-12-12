import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Şehzadelerin gönderildiği sancaklar ve başkent İstanbul (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 4.4)
harita(ax, 25.5, 42.5, 35.5, 46.5)
yer(ax, 28.97, 41.01, "İstanbul (merkez)", dx=4, dy=5, renk=KIRMIZI)
yer(ax, 35.83, 40.65, "Amasya", dx=5, dy=-4)
yer(ax, 27.43, 38.61, "Manisa", dx=5, dy=-4)
yer(ax, 29.98, 39.42, "Kütahya", dx=5, dy=3)
yer(ax, 39.72, 41.00, "Trabzon", dx=0, dy=7)
yer(ax, 30.71, 36.90, "Antalya", dx=5, dy=-4)
yer(ax, 35.38, 45.03, "Kefe", dx=5, dy=-4)
yazi(ax, 34.5, 42.9, "Karadeniz", egik=True, boyut=12)
yazi(ax, 36.0, 35.9, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
