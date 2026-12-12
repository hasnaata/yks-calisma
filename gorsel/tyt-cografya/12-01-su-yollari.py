import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Avrupa ve Orta Doğu'daki önemli boğaz ve kanallar.
fig, ax = sekil(6.5, 5.4)
harita(ax, -14, 62, 8, 60)
yer(ax, -5.6, 36.0, "Cebelitarık", dx=-4, dy=-6)
yer(ax, 1.4, 51.0, "Dover", dx=-5, dy=4)
yer(ax, 9.6, 54.2, "Kiel", dx=5, dy=4)
yer(ax, 28.0, 40.6, "Türk Boğazları", dx=6, dy=5)
yer(ax, 32.35, 30.5, "Süveyş", dx=-5, dy=-5)
yer(ax, 43.4, 12.6, "Babülmendep", dx=-5, dy=-5)
yer(ax, 56.4, 26.6, "Hürmüz", dx=0, dy=8)
yazi(ax, 18.0, 34.2, "Akdeniz", egik=True)
yazi(ax, 35.5, 44.2, "Karadeniz", egik=True)
yazi(ax, -8.0, 46.5, "Atlas\nOkyanusu", egik=True)
yazi(ax, 39.0, 20.0, "Kızıldeniz", egik=True, aci=-55, boyut=11)
kaydet(fig, __file__)
