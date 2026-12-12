import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 4.3)
harita(ax, 24, 80, 20, 52, sinirlar=True)
for b, e, ad, dx, dy in [
    (35.2, 31.78, "Kudüs", -6, -4),
    (34.1, 45.0, "Kırım", -6, 2),
    (38.5, 48.0, "Donbas", 6, 4),
    (46.75, 39.8, "Dağlık Karabağ", -4, -7),
    (38.5, 35.0, "Suriye", 6, -2),
    (75.0, 34.3, "Keşmir", 0, 8),
]:
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=KIRMIZI, boyut=11)
yer(ax, 50.6, 27.3, "Basra Körfezi", dx=8, dy=4, renk=KIRMIZI, boyut=11)
yazi(ax, 33.5, 43.0, "Karadeniz", egik=True, boyut=10)
yazi(ax, 51.2, 44.6, "Hazar\nDenizi", egik=True, boyut=10)
yazi(ax, 29.0, 34.0, "Akdeniz", egik=True, boyut=10)
kaydet(fig, __file__)
