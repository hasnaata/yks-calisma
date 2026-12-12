import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Emeviler: başkent Şam, İstanbul kuşatması, İspanya'ya geçiş ve Puvatya (devlet sınırı çizilmez).
fig, ax = sekil(6.5, 3.6)
harita(ax, -12, 52, 26, 50)
yer(ax, 36.3, 33.5, "Şam", dx=6, dy=-4, renk=YESIL)
yer(ax, 28.97, 41.01, "İstanbul (669)", dx=-4, dy=8)
yer(ax, 44.03, 32.6, "Kerbela", dx=0, dy=-8)
yer(ax, -5.35, 36.14, "Cebelitarık (711)", dx=6, dy=-8)
yer(ax, 0.34, 46.58, "Puvatya (732)", dx=6, dy=4, renk=KIRMIZI)
yer(ax, -4.78, 37.88, "Kurtuba", dx=6, dy=2)
ok(ax, (35.5, 34.5), (30, 40.3), egri=-0.2)
ok(ax, (-5.6, 35.4), (-5.4, 36.6))
ok(ax, (-3.5, 39), (-0.2, 45.8), egri=-0.2)
yazi(ax, 19, 34.3, "Akdeniz", egik=True, boyut=11)
yazi(ax, 14, 29.5, "Kuzey Afrika", boyut=11)
kaydet(fig, __file__)
