import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de can kaybı yüksek bazı depremler (yıl ve yer).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yer(ax, 39.49, 39.75, "Erzincan 1939", dx=-4, dy=6, renk=KIRMIZI)
yer(ax, 40.65, 38.46, "Lice 1975", dx=-5, dy=-4, renk=KIRMIZI)
yer(ax, 43.76, 38.99, "Muradiye\n1976", dx=0, dy=8, renk=KIRMIZI)
yer(ax, 29.82, 40.72, "Gölcük 1999", dx=4, dy=6, renk=KIRMIZI)
yer(ax, 37.20, 37.49, "Pazarcık 2023", dx=-6, dy=-5, renk=KIRMIZI)
yazi(ax, 33.0, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
