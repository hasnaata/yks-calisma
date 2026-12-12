import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: numaralı beş yer (I Muğla çevresi, II Rize, III Konya, IV Erzurum, V Şanlıurfa).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 28.4, 37.2, "I")
numara(ax, 40.5, 40.9, "II")
numara(ax, 32.5, 37.9, "III")
numara(ax, 41.3, 39.9, "IV")
numara(ax, 38.8, 37.2, "V")
yazi(ax, 34.5, 42.4, "Karadeniz", egik=True)
yazi(ax, 33.5, 34.9, "Akdeniz", egik=True)
kaydet(fig, __file__)
