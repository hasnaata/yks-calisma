import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Alıştırma soru 7: numaralı yerler (I Rize, II Konya, III Edirne, IV Aydın, V Gaziantep)
fig, ax = sekil(6.5, 3.5)
turkiye(ax)
numara(ax, 40.52, 41.02, "I")
numara(ax, 32.49, 37.87, "II")
numara(ax, 26.56, 41.68, "III")
numara(ax, 27.84, 37.85, "IV")
numara(ax, 37.38, 37.07, "V")
yazi(ax, 34.0, 42.3, "Karadeniz", egik=True, boyut=11)
yazi(ax, 30.5, 35.3, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
