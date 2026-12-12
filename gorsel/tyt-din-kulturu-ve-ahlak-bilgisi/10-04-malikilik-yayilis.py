import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Malikiliğin yayılışı: Hicaz'dan Mısır, Kuzey Afrika ve Endülüs'e (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 3.4)
harita(ax, -10, 46, 20, 44)
yer(ax, 39.6, 24.5, "Medine", dx=-6, dy=-6)
yer(ax, 31.2, 30.0, "Fustat (Mısır)", dx=6, dy=4)
yer(ax, 10.1, 35.7, "Kayrevan", dx=-4, dy=-8)
yer(ax, -4.8, 37.9, "Kurtuba", dx=4, dy=6)
ok(ax, (38.8, 25.2), (32.0, 29.4), egri=-0.2)
ok(ax, (30.4, 30.2), (11.2, 35.2), egri=0.15)
ok(ax, (9.2, 36.0), (-3.8, 37.7), egri=0.2)
yazi(ax, 19, 38.3, "Akdeniz", egik=True)
yazi(ax, 2, 27, "Kuzey Afrika")
yazi(ax, 42, 28.5, "Hicaz")
yazi(ax, -4, 42.3, "Endülüs")
kaydet(fig, __file__)
