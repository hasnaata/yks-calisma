import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de dört iklim tipine birer örnek şehir.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yer(ax, 30.70, 36.90, "Antalya: Akdeniz", dx=6, dy=-6, renk=KIRMIZI)
yer(ax, 40.52, 41.02, "Rize: Karadeniz", dx=-6, dy=5, renk=YESIL)
yer(ax, 32.48, 37.87, "Konya: Karasal", dx=6, dy=5, renk=SARI)
yer(ax, 42.70, 41.11, "Ardahan:\nSert karasal", dx=-2, dy=-6, renk=MAVI)
kaydet(fig, __file__)
