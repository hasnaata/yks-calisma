import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Ehlisünnet düşüncesinin önemli isimlerinin yaşadığı şehirler (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 3.6)
harita(ax, 38, 72, 26, 44)
yer(ax, 47.8, 30.5, "Basra: Hasan Basri, Eşari", dx=6, dy=-14)
yer(ax, 44.4, 32.0, "Kûfe: Ebu Hanife", dx=-6, dy=8)
yer(ax, 66.96, 39.65, "Semerkant: Matüridi", dx=-6, dy=-8)
yazi(ax, 50.8, 41.2, "Hazar\nDenizi", egik=True)
yazi(ax, 51.5, 27.3, "Basra Körfezi", egik=True)
kaydet(fig, __file__)
