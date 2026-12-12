import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: I Edirne, II İzmir, III Rize, IV Konya, V Şanlıurfa.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 26.56, 41.68, "I")
numara(ax, 27.14, 38.42, "II")
numara(ax, 40.52, 41.02, "III")
numara(ax, 32.49, 37.87, "IV")
numara(ax, 38.79, 37.16, "V")
yazi(ax, 33.0, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
