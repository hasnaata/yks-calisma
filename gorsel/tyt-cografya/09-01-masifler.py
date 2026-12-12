import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de Paleozoyik'te (I. Jeolojik Zaman) oluşmuş masifler ve Zonguldak taş kömürü havzası.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad, dx, dy in [(27.7, 41.75, "Yıldız Dağları", 4, 6), (28.1, 37.9, "Menderes Masifi", 5, -14),
                         (34.2, 39.2, "Kırşehir Masifi", 5, 4), (32.5, 36.4, "Alanya Masifi", 5, -14)]:
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=MAVI)
yer(ax, 31.8, 41.45, "Zonguldak", dx=5, dy=5, renk=KIRMIZI)
yazi(ax, 37.5, 42.0, "Karadeniz", egik=True)
yazi(ax, 31.0, 34.9, "Akdeniz", egik=True)
kaydet(fig, __file__)
