import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Atatürk dönemi dış politika sorunlarının yerleri (bugünkü sınırlar çizilmez)
fig, ax = sekil(6.5, 3.6)
harita(ax, 22.5, 45, 34.5, 43)
yer(ax, 28.98, 41.01, "İstanbul", dx=6, dy=-14, renk=MAVI)
yer(ax, 25.40, 41.12, "Batı Trakya", dx=0, dy=10, renk=MAVI)
yer(ax, 26.40, 40.15, "Boğazlar", dx=8, dy=-14, renk=KIRMIZI)
yer(ax, 32.85, 39.93, "Ankara", dx=6, dy=-6)
yer(ax, 36.16, 36.20, "Hatay", dx=8, dy=-12, renk=KIRMIZI)
yer(ax, 34.64, 36.80, "Mersin", dx=-56, dy=-6, renk=SARI)
yer(ax, 35.32, 37.00, "Adana", dx=4, dy=8, renk=SARI)
yer(ax, 43.13, 36.34, "Musul", dx=-20, dy=-16, renk=KIRMIZI)
yazi(ax, 34.5, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.2, "Akdeniz", egik=True)
yazi(ax, 25.0, 38.3, "Ege\nDenizi", egik=True, boyut=10)
kaydet(fig, __file__)
