import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: numaralı su yolları. I Cebelitarık, II Türk Boğazları, III Süveyş, IV Babülmendep, V Hürmüz.
fig, ax = sekil(6.5, 4.4)
harita(ax, -10, 62, 8, 47)
numara(ax, -5.6, 36.0, "I")
numara(ax, 28.0, 40.6, "II")
numara(ax, 32.35, 30.3, "III")
numara(ax, 43.4, 12.6, "IV")
numara(ax, 56.4, 26.6, "V")
yazi(ax, 50.5, 28.8, "Basra\nKörfezi", egik=True, boyut=10, isaret=(50.5, 27.2))
yazi(ax, 18.0, 34.2, "Akdeniz", egik=True)
yazi(ax, 35.5, 43.7, "Karadeniz", egik=True)
kaydet(fig, __file__)
