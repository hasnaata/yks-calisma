import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.4)
dunya(ax)
enlem(ax, 0, "Ekvator", renk=SOLUK)
numara(ax, -62, -4, "I")       # Amazon havzası
numara(ax, 12, 24, "II")       # Büyük Sahra
numara(ax, 100, 62, "III")     # Orta Sibirya
numara(ax, -98, 67, "IV")      # Kuzey Kanada
numara(ax, -62, -35, "V")      # Pampa
kaydet(fig, __file__)
