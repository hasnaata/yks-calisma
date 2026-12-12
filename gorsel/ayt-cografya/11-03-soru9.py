import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.4)
turkiye(ax)
numara(ax, 29.12, 37.92, "I")     # Pamukkale
numara(ax, 34.83, 38.64, "II")    # Göreme
numara(ax, 29.12, 40.08, "III")   # Uludağ
numara(ax, 42.23, 38.63, "IV")    # Nemrut (Bitlis)
numara(ax, 29.12, 36.55, "V")     # Ölüdeniz
yazi(ax, 34.5, 42.6, "Karadeniz", egik=True)
yazi(ax, 32.5, 35.2, "Akdeniz", egik=True)
kaydet(fig, __file__)
