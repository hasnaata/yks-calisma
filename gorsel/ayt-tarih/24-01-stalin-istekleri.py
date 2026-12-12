import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# 1945 sonrası SSCB'nin Türkiye'den istekleri: Boğazlar ile Kars ve Ardahan (sınır çizilmez)
fig, ax = sekil(6.5, 3.6)
harita(ax, 25, 45.5, 35.5, 44.5)
yer(ax, 28.98, 41.01, "İstanbul Boğazı", dx=6, dy=4, renk=KIRMIZI)
yer(ax, 26.40, 40.15, "Çanakkale Boğazı", dx=6, dy=-8, renk=KIRMIZI)
yer(ax, 43.10, 40.60, "Kars", dx=6, dy=-8, renk=KIRMIZI)
yer(ax, 42.70, 41.11, "Ardahan", dx=-8, dy=-4, renk=KIRMIZI)
yer(ax, 32.85, 39.93, "Ankara", dx=6, dy=-6)
yazi(ax, 34.0, 43.0, "Karadeniz", egik=True)
yazi(ax, 33.0, 36.4, "Akdeniz", egik=True)
kaydet(fig, __file__)
