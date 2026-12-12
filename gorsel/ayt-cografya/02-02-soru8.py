import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Alıştırma sorusu: numaralı şehirler (I Soma, II Gölcük, III Nevşehir, IV Batman, V Rize)
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 27.61, 39.19, "I")
numara(ax, 29.82, 40.72, "II")
numara(ax, 34.71, 38.62, "III")
numara(ax, 41.13, 37.88, "IV")
numara(ax, 40.52, 41.02, "V")
kaydet(fig, __file__)
