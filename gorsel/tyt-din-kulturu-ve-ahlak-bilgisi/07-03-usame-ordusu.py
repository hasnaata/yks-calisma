import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Hz. Peygamber'in Medine'de hazırladığı ve Üsame bin Zeyd'i komutan atadığı ordunun yönü (sınır çizilmez).
fig, ax = sekil(5.4, 5.4)
harita(ax, 30, 50, 17, 37)
yer(ax, 39.61, 24.47, "Medine", dx=6, dy=-2)
yer(ax, 39.83, 21.42, "Mekke", dx=6, dy=-4)
yer(ax, 36.3, 33.5, "Şam", dx=6, dy=0)
ok(ax, (39.4, 24.9), (36.9, 32.2), renk=MAVI, egri=-0.1)
yazi(ax, 40.2, 34.6, "Suriye bölgesi", boyut=12, renk=MAVI)
yazi(ax, 45, 27.5, "Arap\nYarımadası", boyut=12)
yazi(ax, 37.6, 19.6, "Kızıldeniz", egik=True, boyut=10, aci=-55)
yazi(ax, 32.5, 34.8, "Akdeniz", egik=True, boyut=10)
kaydet(fig, __file__)
