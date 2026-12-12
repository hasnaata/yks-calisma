import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 4.3)
harita(ax, 24, 80, 20, 52, sinirlar=True)
numara(ax, 34.1, 45.0, "I")
numara(ax, 46.75, 39.8, "II")
numara(ax, 38.5, 35.0, "III")
numara(ax, 50.6, 27.3, "IV")
numara(ax, 75.0, 34.3, "V")
yazi(ax, 33.5, 42.6, "Karadeniz", egik=True, boyut=10)
yazi(ax, 51.2, 44.6, "Hazar\nDenizi", egik=True, boyut=10)
yazi(ax, 29.0, 34.0, "Akdeniz", egik=True, boyut=10)
kaydet(fig, __file__)
