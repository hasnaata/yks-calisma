import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# 1596-1700 arası kale, kuşatma ve antlaşma yerleri (devlet sınırı çizilmez)
fig, ax = sekil(6.5, 4.6)
harita(ax, 9, 42, 34, 51.5)
yer(ax, 28.97, 41.01, "İstanbul", dx=5, dy=-8, renk=KIRMIZI)
yer(ax, 16.37, 48.21, "Viyana (1683)", dx=-5, dy=7)
yer(ax, 18.16, 47.99, "Uyvar (1663)", dx=-5, dy=-12)
yer(ax, 20.38, 47.90, "Eğri (1596)", dx=6, dy=-8)
yer(ax, 19.93, 45.20, "Karlofça (1699)", dx=6, dy=-4)
yer(ax, 26.58, 48.68, "Kamaniçe (1672)", dx=6, dy=4)
yer(ax, 39.42, 47.11, "Azak (1700)", dx=-5, dy=-10)
yer(ax, 25.13, 35.34, "Girit, Kandiye (1669)", dx=6, dy=-4)
yazi(ax, 34.0, 43.2, "Karadeniz", egik=True, boyut=11)
yazi(ax, 21.0, 37.0, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
