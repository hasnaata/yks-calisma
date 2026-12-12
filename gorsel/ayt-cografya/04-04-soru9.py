import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 9: I Hamitabat (Kırklareli), II Soma (Manisa), III Sarayköy (Denizli), IV Akkuyu (Mersin), V Keban (Elazığ)
fig, ax = sekil(6.5, 3.4)
turkiye(ax, akarsular=True)
numara(ax, 27.35, 41.4, "I")
numara(ax, 27.6, 39.19, "II")
numara(ax, 28.93, 37.92, "III")
numara(ax, 33.53, 36.14, "IV")
numara(ax, 38.75, 38.8, "V")
yazi(ax, 35.5, 42.3, "Karadeniz", egik=True, boyut=11)
yazi(ax, 31.0, 35.2, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
