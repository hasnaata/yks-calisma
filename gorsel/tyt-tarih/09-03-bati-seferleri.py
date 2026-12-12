import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Kanuni dönemi batıdaki seferler ve Akdeniz: savaş ve kuşatma yerleri (sınır çizilmez)
fig, ax = sekil(6.5, 4.6)
harita(ax, 11, 32, 34.5, 49.8)
yer(ax, 28.97, 41.01, "İstanbul", dx=-5, dy=-5)
yer(ax, 20.46, 44.82, "Belgrad (1521)", dx=6, dy=-2)
yer(ax, 18.68, 45.99, "Mohaç (1526)", dx=6, dy=2)
yer(ax, 19.04, 47.50, "Budin", dx=6, dy=3)
yer(ax, 16.37, 48.21, "Viyana (1529)", dx=-5, dy=5)
yer(ax, 17.80, 46.08, "Zigetvar (1566)", dx=-5, dy=-5)
yer(ax, 28.22, 36.43, "Rodos (1522)", dx=-5, dy=5)
yer(ax, 20.75, 38.96, "Preveze (1538)", dx=-5, dy=-6)
yazi(ax, 18.5, 41.3, "Adriyatik\nDenizi", egik=True, boyut=10, aci=-40)
yazi(ax, 31.0, 43.4, "Karadeniz", egik=True, boyut=11)
yazi(ax, 22.5, 35.4, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
