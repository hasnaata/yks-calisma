import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 4.4)
harita(ax, -12, 66, 8, 47)
numara(ax, -5.6, 36.0, "I")
numara(ax, 28.9, 40.8, "II")
numara(ax, 32.4, 30.6, "III")
numara(ax, 43.4, 12.6, "IV")
numara(ax, 56.4, 26.5, "V")
yazi(ax, 18, 34.5, "Akdeniz", egik=True)
yazi(ax, 51, 28.8, "Basra\nKörfezi", egik=True, boyut=10)
yazi(ax, 38.5, 21, "Kızıldeniz", egik=True, boyut=10, aci=-55)
yazi(ax, 61, 15, "Hint\nOkyanusu", egik=True, boyut=10)
yer(ax, 14.25, 40.85, "Napoli", dx=-4, dy=-8, boyut=11)
kaydet(fig, __file__)
