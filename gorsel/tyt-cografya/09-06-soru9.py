import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 9: numaralı Türkiye haritası. I Pamukkale, II Kapadokya, III Ağrı Dağı, IV Bafra, V Karapınar.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 29.12, 37.92, "I")
numara(ax, 34.83, 38.64, "II")
numara(ax, 44.30, 39.70, "III")
numara(ax, 35.95, 41.55, "IV")
numara(ax, 33.55, 37.72, "V")
yazi(ax, 32.3, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
