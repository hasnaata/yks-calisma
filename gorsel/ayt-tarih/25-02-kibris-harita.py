import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Kıbrıs ve Anadolu kıyısı: 20 Temmuz 1974 çıkarmasının yönü ve adadaki başlıca şehirler (sınır çizilmez)
fig, ax = sekil(6.5, 4.0)
harita(ax, 31.6, 36.8, 34.2, 37.2)
ok(ax, (34.55, 36.72), (33.33, 35.42), renk=KIRMIZI, egri=0.15)
yer(ax, 34.63, 36.80, "Mersin", dx=6, dy=2)
yer(ax, 33.32, 35.34, "Girne", dx=-8, dy=4, renk=KIRMIZI)
yer(ax, 33.36, 35.17, "Lefkoşa", dx=0, dy=-12, renk=MAVI)
yer(ax, 33.94, 35.12, "Mağusa", dx=6, dy=-2)
yer(ax, 32.42, 34.77, "Baf", dx=-6, dy=-6)
yazi(ax, 32.3, 35.75, "Akdeniz", egik=True)
yazi(ax, 33.0, 36.85, "ANADOLU", renk=SOLUK, boyut=11)
kaydet(fig, __file__)
