import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# 1815-1878 arası olayların yerleri (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 4.2)
harita(ax, 19, 46, 35, 48)
yer(ax, 21.69, 36.91, "Navarin", dx=0.3, dy=-0.9)
yazi(ax, 22.2, 37.9, "Mora")
yer(ax, 30.73, 46.48, "Odesa")
yer(ax, 26.56, 41.68, "Edirne", dx=-3.2, dy=0.3)
yer(ax, 28.98, 41.01, "İstanbul")
yer(ax, 28.82, 40.96, "Ayastefanos", dx=-5.6, dy=-0.9)
yazi(ax, 34.3, 45.3, "Kırım")
yazi(ax, 25.5, 44.3, "Tuna cephesi")
yazi(ax, 42.5, 41.3, "Kafkas\ncephesi")
yazi(ax, 34.5, 43.3, "Karadeniz", egik=True)
yazi(ax, 25.5, 35.7, "Akdeniz", egik=True)
kaydet(fig, __file__)
