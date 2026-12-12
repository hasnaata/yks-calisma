import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# II. Dönem (Anadolu) Türk beyliklerinin merkezleri; denizcilikle uğraşanlar mavi (sınır çizilmez)
fig, ax = sekil(6.5, 3.7)
harita(ax, 25.8, 38.6, 35.8, 42.2)
B = 10
yer(ax, 27.88, 39.65, "Karesi", dx=-5, dy=3, renk=MAVI, boyut=B)
yer(ax, 27.43, 38.61, "Saruhan", dx=-5, dy=0, renk=MAVI, boyut=B)
yer(ax, 27.84, 37.85, "Aydın", dx=-5, dy=0, renk=MAVI, boyut=B)
yer(ax, 28.36, 37.21, "Menteşe", dx=-5, dy=-3, renk=MAVI, boyut=B)
yer(ax, 33.78, 41.38, "Candar", dx=5, dy=0, renk=MAVI, boyut=B)
yer(ax, 30.18, 40.02, "Osmanlı", dx=0, dy=6, renk=KIRMIZI, boyut=B)
yer(ax, 29.98, 39.42, "Germiyan", dx=5, dy=-3, boyut=B)
yer(ax, 30.55, 37.76, "Hamit", dx=0, dy=-6, boyut=B)
yer(ax, 32.49, 37.87, "Karaman", dx=0, dy=6, boyut=B)
yer(ax, 35.32, 37.00, "Ramazan", dx=0, dy=-6, boyut=B)
yer(ax, 36.94, 37.58, "Dulkadir", dx=0, dy=6, boyut=B)
yer(ax, 37.02, 39.75, "Eretna", dx=0, dy=6, boyut=B)
yazi(ax, 33.0, 42.0 - 0.1, "Karadeniz", egik=True, boyut=11)
yazi(ax, 31.5, 36.2, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
