import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 5.2)
harita(ax, -4, 50, 17, 56, sinirlar=True)
numara(ax, 4.30, 52.08, "I")
numara(ax, 2.35, 48.86, "II")
numara(ax, 28.98, 41.01, "III")
numara(ax, 44.37, 33.31, "IV")
numara(ax, 39.17, 21.54, "V")
kaydet(fig, __file__)
