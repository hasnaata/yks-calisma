import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: numaralı göller. I Abant, II Salda, III Tuz Gölü, IV Hazar Gölü, V Çıldır Gölü.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 31.28, 40.60, "I")
numara(ax, 29.68, 37.55, "II")
numara(ax, 33.45, 38.75, "III")
numara(ax, 39.40, 38.48, "IV")
numara(ax, 43.23, 41.13, "V")
yazi(ax, 33.0, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
