import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Sevr Antlaşması (1920) ile Anadolu'nun paylaşımı: bölgeler yalnızca yazıyla gösterilir, sınır çizilmez.
fig, ax = sekil(6.5, 3.9)
harita(ax, 25.5, 44.8, 35.8, 42.3)
yer(ax, 28.97, 41.01, "İstanbul", dx=5, dy=5, boyut=10)
yer(ax, 32.85, 39.93, "Ankara", dx=5, dy=5, boyut=10)
yer(ax, 27.14, 38.42, "İzmir", dx=-5, dy=-8, boyut=10)
yazi(ax, 27.0, 41.65, "Doğu Trakya\nYunanistan'a", renk=MAVI, boyut=10)
yazi(ax, 28.3, 38.95, "Yunanistan'a", renk=MAVI, boyut=10)
yazi(ax, 27.9, 40.25, "Boğazlar\nKomisyonu", renk=SARI, boyut=10)
yazi(ax, 31.6, 37.6, "İtalyan\nbölgesi", renk=YESIL, boyut=11)
yazi(ax, 36.6, 37.5, "Fransız\nbölgesi", renk=KIRMIZI, boyut=11)
yazi(ax, 42.3, 40.4, "Ermenistan", renk=KIRMIZI, boyut=11)
yazi(ax, 41.6, 38.2, "Kürdistan", renk=KIRMIZI, boyut=11)
yazi(ax, 36.4, 40.4, "Osmanlı'ya\nbırakılan", boyut=11)
yazi(ax, 37.5, 42.0, "Karadeniz", egik=True, boyut=11)
yazi(ax, 30.5, 35.95, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
