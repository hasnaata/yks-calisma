import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Konya Ovası Projesi: Göksu havzasındaki suyun bir kısmı Toroslar'ı aşan tünelle Konya Ovası'na aktarılır.
fig, ax = sekil(6.0, 4.4)
turkiye(ax, akarsular=True, kutu=(30.6, 35.6, 36.1, 39.1))
alan(ax, [(32.0, 37.3), (33.9, 37.25), (34.3, 37.8), (33.7, 38.3), (32.6, 38.25), (32.0, 37.85)], renk=YESIL, alfa=0.22)
yazi(ax, 33.4, 37.7, "Konya Ovası", boyut=12, renk=YESIL)
yer(ax, 32.49, 37.87, "Konya", dx=-6, dy=5)
yer(ax, 33.22, 37.18, "Karaman", dx=6, dy=-4)
yer(ax, 33.93, 36.38, "Silifke", dx=6, dy=-2)
ok(ax, (32.45, 36.95), (32.65, 37.45), renk=MAVI)
yazi(ax, 31.75, 37.05, "Aktarılan su", boyut=11, renk=MAVI)
yazi(ax, 33.0, 36.55, "Göksu", boyut=11, renk=MAVI)
yazi(ax, 31.6, 36.45, "Akdeniz", egik=True)
yazi(ax, 33.3, 38.75, "Tuz Gölü", egik=True, boyut=10)
kaydet(fig, __file__)
