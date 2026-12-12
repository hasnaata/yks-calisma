import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 8: dört kalkınma projesi alanı numaralı (I: KOP, II: GAP, III: DOKAP, IV: DAP).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 33.2, 38.0, "I")
numara(ax, 39.3, 37.35, "II")
numara(ax, 39.0, 40.75, "III")
numara(ax, 41.8, 39.4, "IV")
yazi(ax, 34.5, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.4, "Akdeniz", egik=True)
kaydet(fig, __file__)
