import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de bazı doğal kaynak örnekleri: bor, krom, mermer, jeotermal, hidroelektrik
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yer(ax, 30.52, 39.29, "Kırka: bor", dx=4, dy=5)
yer(ax, 30.75, 38.86, "İscehisar: mermer", dx=4, dy=-6)
yer(ax, 28.85, 37.95, "Kızıldere: jeotermal", dx=0, dy=-6)
yer(ax, 39.73, 38.63, "Guleman: krom", dx=0, dy=6)
yer(ax, 38.32, 37.48, "Atatürk Barajı: HES", dx=0, dy=-6)
kaydet(fig, __file__)
