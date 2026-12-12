import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Orta Çağ imparatorluklarının merkezleri ve iki savaş yeri (sınır çizilmez; yalnızca nokta)
fig, ax = sekil(6.5, 3.4)
harita(ax, 20, 125, 18, 56)
yer(ax, 28.98, 41.01, "İstanbul", dx=-6, dy=6)
yer(ax, 44.58, 33.09, "Medain (Sasani)", dx=-4, dy=-14)
yer(ax, 48.4, 34.2, "Nihavend", dx=4, dy=4)
yer(ax, 72.2, 42.5, "Talas", dx=4, dy=4)
yer(ax, 102.8, 47.2, "Karakurum", dx=-10, dy=6)
yer(ax, 108.9, 34.3, "Çang-an (Çin)", dx=-6, dy=-12)
kaydet(fig, __file__)
