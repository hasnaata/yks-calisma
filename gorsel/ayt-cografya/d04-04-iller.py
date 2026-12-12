import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Deneme 4, Soru 4: dört il harfle işaretli (K: Samsun, L: Malatya, M: Kilis, N: Kırıkkale).
fig, ax = sekil(6.5, 3.4)
turkiye(ax, iller=True)
numara(ax, 36.0, 41.2, "K")
numara(ax, 38.2, 38.4, "L")
numara(ax, 37.1, 36.78, "M")
numara(ax, 33.6, 39.85, "N")
yazi(ax, 34.5, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.4, "Akdeniz", egik=True)
kaydet(fig, __file__)
