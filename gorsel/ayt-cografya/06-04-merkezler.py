import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 5.2)
harita(ax, -4, 50, 17, 56, sinirlar=True)
yer(ax, 4.30, 52.08, "Lahey", dx=-6, dy=4)
yer(ax, 4.35, 50.85, "Brüksel", dx=7, dy=-2)
yer(ax, 2.35, 48.86, "Paris", dx=-6, dy=-14)
yer(ax, 28.98, 41.01, "İstanbul", dx=-6, dy=6)
yer(ax, 39.17, 21.54, "Cidde", dx=7, dy=-4)
yer(ax, 44.37, 33.31, "Bağdat", dx=-6, dy=6)
yazi(ax, 18, 35, "Akdeniz", egik=True)
yazi(ax, 34.5, 43.6, "Karadeniz", egik=True)
kaydet(fig, __file__)
