import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 9: I Yukatan (Maya), II Nil (Mısır), III Fırat-Dicle (Mezopotamya), IV İndus-Ganj (Hint), V Sarı Irmak (Çin)
fig, ax = sekil(6.5, 3.0)
harita(ax, -115, 125, -10, 52)
numara(ax, -89.0, 20.5, "I")
numara(ax, 31.2, 26.5, "II")
numara(ax, 44.5, 33.0, "III")
numara(ax, 76.0, 27.0, "IV")
numara(ax, 112.0, 35.0, "V")
yazi(ax, -40, 25, "Atlas\nOkyanusu", egik=True, boyut=11)
yazi(ax, 75, 2, "Hint Okyanusu", egik=True, boyut=11)
kaydet(fig, __file__)
