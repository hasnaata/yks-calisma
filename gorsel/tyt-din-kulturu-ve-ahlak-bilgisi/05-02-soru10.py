import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Alıştırma 10. soru: numaralı şehirler (I Kurtuba, II Kahire, III Bağdat, IV Buhara, V Agra)
fig, ax = sekil(6.5, 3.6)
harita(ax, -10, 82, 12, 49)
numara(ax, -4.78, 37.88, "I")
numara(ax, 31.24, 30.04, "II")
numara(ax, 44.36, 33.31, "III")
numara(ax, 64.42, 39.77, "IV")
numara(ax, 78.01, 27.18, "V")
yazi(ax, 18, 35.3, "Akdeniz", egik=True, boyut=11)
yazi(ax, 62, 17.5, "Hint\nOkyanusu", egik=True, boyut=11)
kaydet(fig, __file__)
