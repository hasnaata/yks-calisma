import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Mustafa Kemal'in hayatına yön veren şehirler (bugünkü sınırlar çizilmez)
fig, ax = sekil(6.5, 4.6)
harita(ax, 19, 40, 31, 45)
yer(ax, 22.94, 40.64, "Selanik", dx=4, dy=-6)
yer(ax, 21.33, 41.03, "Manastır", dx=-5, dy=5)
yer(ax, 23.32, 42.70, "Sofya", dx=5, dy=4)
yer(ax, 28.97, 41.01, "İstanbul", dx=5, dy=4)
yer(ax, 36.29, 33.51, "Şam", dx=6, dy=0)
yazi(ax, 34.5, 43.2, "Karadeniz", egik=True)
yazi(ax, 30.0, 33.5, "Akdeniz", egik=True)
yazi(ax, 34.0, 39.0, "Anadolu", boyut=11, renk=SOLUK)
kaydet(fig, __file__)
