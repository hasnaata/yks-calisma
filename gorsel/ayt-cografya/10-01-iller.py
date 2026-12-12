import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Yönetsel bölge: Türkiye'nin 81 ili. İl sınırları ince gri çizgilerle.
fig, ax = sekil(6.5, 3.4)
turkiye(ax, iller=True)
yer(ax, 32.85, 39.93, "Ankara", dx=5, dy=4)
yer(ax, 28.98, 41.01, "İstanbul", dx=-5, dy=5)
yer(ax, 27.14, 38.42, "İzmir", dx=6, dy=-5)
yer(ax, 41.27, 39.90, "Erzurum", dx=5, dy=4)
yer(ax, 32.49, 37.87, "Konya", dx=-5, dy=-5)
yazi(ax, 34.5, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.4, "Akdeniz", egik=True)
kaydet(fig, __file__)
