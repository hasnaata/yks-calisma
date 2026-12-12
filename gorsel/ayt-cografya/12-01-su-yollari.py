import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 4.4)
harita(ax, -12, 66, 8, 47)
yer(ax, -5.6, 36.0, "Cebelitarık\nBoğazı", dx=0, dy=-8, renk=KIRMIZI, boyut=11)
yer(ax, 28.9, 40.6, "Türk\nBoğazları", dx=-6, dy=5, renk=KIRMIZI, boyut=11)
yer(ax, 32.4, 30.6, "Süveyş\nKanalı", dx=-6, dy=-4, renk=KIRMIZI, boyut=11)
yer(ax, 43.4, 12.6, "Babülmendep\nBoğazı", dx=-6, dy=-2, renk=KIRMIZI, boyut=11)
yer(ax, 56.4, 26.5, "Hürmüz\nBoğazı", dx=5, dy=5, renk=KIRMIZI, boyut=11)
yazi(ax, 18, 34.5, "Akdeniz", egik=True)
yazi(ax, 38.5, 21, "Kızıldeniz", egik=True, boyut=10, aci=-55)
yazi(ax, 51, 28.6, "Basra\nKörfezi", egik=True, boyut=10)
yazi(ax, 35, 44, "Karadeniz", egik=True)
yazi(ax, -8, 42, "Atlas\nOkyanusu", egik=True, boyut=10)
yazi(ax, 61, 15, "Hint\nOkyanusu", egik=True, boyut=10)
kaydet(fig, __file__)
