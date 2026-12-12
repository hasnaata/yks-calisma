import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Portekizlilerin Ümit Burnu üzerinden Hindistan yolu (kırmızı) ve Osmanlı Hint Deniz Seferleri (mavi). Sınır çizilmez.
fig, ax = sekil(6.5, 5.6)
harita(ax, -22, 82, -40, 46)
yer(ax, -9.14, 38.72, "Lizbon", dx=-5, dy=5)
yer(ax, 18.47, -34.36, "Ümit Burnu", dx=6, dy=-4)
yer(ax, 75.78, 11.25, "Kalikut", dx=-7, dy=2)
yer(ax, 28.97, 41.01, "İstanbul", dx=5, dy=4)
yer(ax, 32.55, 29.97, "Süveyş", dx=-5, dy=-2)
yer(ax, 47.8, 30.5, "Basra", dx=5, dy=4)
yer(ax, 70.98, 20.71, "Diu", dx=5, dy=4)
ok(ax, (-12, 36), (12, -36), egri=0.35)
ok(ax, (21, -36), (75.2, 9.2), egri=0.3)
ok(ax, (33.3, 28.3), (43.5, 13.2), renk=MAVI); ok(ax, (44.5, 12.5), (69.5, 19.8), renk=MAVI, egri=0.2)
yazi(ax, -10, 5, "Atlas\nOkyanusu", egik=True, boyut=11)
yazi(ax, 52, -12, "Hint\nOkyanusu", egik=True, boyut=11)
yazi(ax, 20, 15, "AFRİKA", boyut=11, renk=SOLUK)
kaydet(fig, __file__)
