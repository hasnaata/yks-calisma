import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türklerin Malazgirt'e kadar Anadolu'ya gelişleri: Kafkasları aşan Hun ve Sabar akınları (kırmızı),
# doğudan Selçuklu akınları (mavi). Sınır çizilmez; oklar temsilîdir.
fig, ax = sekil(6.5, 3.6)
harita(ax, 26, 49, 34.5, 44.5)
ok(ax, (46.5, 43.6), (37.0, 39.2), egri=0.25)
ok(ax, (48.5, 37.6), (43.2, 39.4), renk=MAVI, egri=-0.1)
yer(ax, 41.67, 39.98, "Pasinler 1048", dx=-6, dy=6)
yer(ax, 43.57, 40.51, "Ani 1064", dx=6, dy=-6)
yer(ax, 42.53, 39.14, "Malazgirt 1071", dx=0, dy=-9)
yer(ax, 35.48, 38.73, "Kayseri", dx=6, dy=-6)
yer(ax, 32.48, 37.87, "Konya", dx=-6, dy=-4)
yer(ax, 32.85, 39.93, "Ankara", dx=-6, dy=5)
yazi(ax, 34.5, 43.0, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
yazi(ax, 46.6, 41.6, "Kafkaslar", boyut=11, renk=KIRMIZI)
kaydet(fig, __file__)
