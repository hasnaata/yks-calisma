import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 28.1, 41.63, "I")
numara(ax, 36.33, 41.3, "II")
numara(ax, 41.27, 39.9, "III")
numara(ax, 35.82, 36.85, "IV")
numara(ax, 44.1, 39.55, "V")
yazi(ax, 34.5, 42.3, "Karadeniz", egik=True)
yazi(ax, 30.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
