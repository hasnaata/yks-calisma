import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.6)
harita(ax, -125, 80, -25, 55)
yer(ax, -110.6, 44.6, "Yellowstone", dx=6, dy=4)
yer(ax, -90.5, -0.6, "Galapagos", dx=6, dy=-6, renk=KIRMIZI)
yer(ax, 21.5, 8.9, "Manovo-Gounda\nSt Floris", dx=-6, dy=-8, renk=KIRMIZI)
yer(ax, 67.8, 34.8, "Bamiyan", dx=-6, dy=6, renk=KIRMIZI)
yer(ax, 29.1, 37.9, "Pamukkale", dx=-6, dy=6)
yazi(ax, -40, 20, "Atlas\nOkyanusu", egik=True)
yazi(ax, -115, 10, "Büyük\nOkyanus", egik=True)
yazi(ax, 70, -12, "Hint\nOkyanusu", egik=True)
kaydet(fig, __file__)
