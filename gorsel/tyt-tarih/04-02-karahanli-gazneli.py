import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Karahanlı ve Gazneli merkezleri (bugünkü sınırlar yok; devlet sınırı çizilmez)
fig, ax = sekil(6.5, 3.6)
harita(ax, 44, 84, 22, 46)
yer(ax, 75.20, 42.75, "Balasagun", dx=5, dy=5)
yer(ax, 75.99, 39.47, "Kaşgar", dx=5, dy=-6)
yer(ax, 66.96, 39.65, "Semerkant", dx=-5, dy=5)
yer(ax, 68.42, 33.55, "Gazne", dx=-5, dy=-6)
yer(ax, 77.21, 28.61, "Delhi", dx=5, dy=-6)
yer(ax, 44.37, 33.31, "Bağdat", dx=5, dy=-6)
ok(ax, (69.2, 32.6), (76.5, 29.2), renk=SARI, egri=0.25)
yazi(ax, 72.5, 35.9, "Karahanlılar", renk=MAVI, boyut=11)
yazi(ax, 63.5, 30.0, "Gazneliler", renk=SARI, boyut=11)
yazi(ax, 76.5, 24.8, "Hindistan seferleri", renk=SARI, boyut=9.5)
yazi(ax, 51, 41.5, "Hazar\nDenizi", egik=True, boyut=9.5)
kaydet(fig, __file__)
