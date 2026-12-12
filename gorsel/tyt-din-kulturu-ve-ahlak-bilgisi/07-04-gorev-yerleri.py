import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Genç sahabilerin görev yaptığı ya da hicret ettiği yerler (bugünkü sınırlar yok; yalnızca şehir ve bölge).
fig, ax = sekil(5.4, 5.8)
harita(ax, 30, 50, 10, 34)
yer(ax, 39.83, 21.42, "Mekke", dx=7, dy=-2)
yer(ax, 39.61, 24.47, "Medine", dx=6, dy=0)
yer(ax, 35.70, 31.10, "Mute", dx=6, dy=0)
yer(ax, 44.21, 15.35, "Yemen (San'a)", dx=0, dy=-8)
yer(ax, 38.72, 14.13, "Habeşistan", dx=-6, dy=-6)
ok(ax, (39.4, 21.1), (38.9, 14.6), egri=0.2)
ok(ax, (39.9, 21.9), (39.7, 24.0), egri=-0.4)
yazi(ax, 46.0, 20.0, "Arap\nYarımadası", boyut=12)
yazi(ax, 36.3, 24.6, "Kızıldeniz", egik=True, boyut=10, aci=-55)
yazi(ax, 32.5, 33.2, "Akdeniz", egik=True, boyut=10)
kaydet(fig, __file__)
