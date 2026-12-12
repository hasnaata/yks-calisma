import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Avrupa'dan Doğu Asya'ya iki deniz rotası: Süveyş Kanalı ve Ümit Burnu.
fig, ax = sekil(6.5, 4.0)
harita(ax, -95, 140, -50, 62)
sv = [(4.0, 51.5), (1.0, 50.5), (-5.5, 48.8), (-10.0, 44.0), (-9.5, 37.0), (-5.6, 36.0), (12.0, 37.0), (32.3, 31.5), (32.5, 29.5), (38.0, 21.0),
      (43.4, 12.6), (60.0, 10.0), (80.0, 5.5), (94.0, 6.5), (98.0, 5.0), (100.5, 3.0), (104.0, 1.3), (110.0, 10.0), (121.0, 30.5)]
ub = [(4.0, 51.5), (1.0, 50.5), (-5.5, 48.8), (-12.0, 43.0), (-20.0, 20.0), (-5.0, 0.0), (8.0, -20.0), (18.5, -36.5), (35.0, -34.0), (60.0, -20.0),
      (80.0, -3.0), (95.0, 4.0), (100.5, 3.0)]
ax.plot(*zip(*sv), color=MAVI, lw=2.2, zorder=4)
ax.plot(*zip(*ub), color=KIRMIZI, lw=2.2, ls=(0, (5, 3)), zorder=4)
yer(ax, 4.0, 51.5, "Rotterdam", dx=-5, dy=5)
yer(ax, 121.0, 30.5, "Şanghay", dx=-5, dy=6)
yer(ax, 32.35, 30.5, "Süveyş", dx=6, dy=4, renk=MAVI)
yer(ax, 18.5, -34.4, "Ümit Burnu", dx=-4, dy=-7, renk=KIRMIZI)
yer(ax, 100.5, 3.0, "Malakka", dx=-2, dy=-9)
yer(ax, -79.7, 9.1, "Panama", dx=-4, dy=-6)
yazi(ax, -45, 5, "Atlas\nOkyanusu", egik=True, boyut=11)
yazi(ax, 75, -25, "Hint\nOkyanusu", egik=True, boyut=11)
kaydet(fig, __file__)
