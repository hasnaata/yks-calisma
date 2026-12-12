import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 5.0)
turkiye(ax, kutu=(25.0, 60.0, 20.0, 50.0))
numara(ax, 42.0, 47.5, "I")
numara(ax, 47.6, 40.3, "II")
numara(ax, 54.0, 32.5, "III")
numara(ax, 45.0, 24.0, "IV")
numara(ax, 43.2, 33.2, "V")
yazi(ax, 33.5, 39.0, "Türkiye")
yazi(ax, 34.0, 43.4, "Karadeniz", egik=True)
yazi(ax, 51.0, 42.0, "Hazar\nDenizi", egik=True, boyut=10)
yazi(ax, 30.0, 34.0, "Akdeniz", egik=True)
yazi(ax, 51.5, 27.5, "Basra\nKörfezi", egik=True, boyut=10)
kaydet(fig, __file__)
