import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Dünya haritası: özel enlemler ve başlangıç meridyeni.
fig, ax = sekil(6.5, 3.9)
harita(ax, -180, 180, -78, 84)
for d, ad, r in ((66.55, "Kuzey Kutup Dairesi 66°33' K", YESIL), (23.45, "Yengeç Dönencesi 23°27' K", SARI),
                 (0, "Ekvator 0°", KIRMIZI), (-23.45, "Oğlak Dönencesi 23°27' G", SARI),
                 (-66.55, "Güney Kutup Dairesi 66°33' G", YESIL)):
    enlem(ax, d, ad, renk=r)
boylam(ax, 0, "Greenwich 0°", renk=MAVI)
yazi(ax, -100, 45, "Batı yarım küre", boyut=11, renk=SOLUK)
yazi(ax, 95, 45, "Doğu yarım küre", boyut=11, renk=SOLUK)
kaydet(fig, __file__)
