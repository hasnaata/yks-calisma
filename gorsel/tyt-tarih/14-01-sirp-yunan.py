import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Sırp ve Yunan isyanlarıyla ilgili yerler. Devlet sınırı çizilmez; yalnızca yerler gösterilir.
fig, ax = sekil(6.5, 4.6)
harita(ax, 17, 31, 35.5, 46)
yer(ax, 20.46, 44.82, "Belgrad (1804)", dx=5, dy=4, renk=MAVI)
yer(ax, 26.10, 44.43, "Bükreş (1812)", dx=5, dy=4)
yer(ax, 26.56, 41.68, "Edirne (1829)", dx=5, dy=4)
yer(ax, 28.97, 41.01, "İstanbul", dx=-8, dy=-12)
yer(ax, 22.37, 37.51, "Mora (1821)", dx=6, dy=4, renk=KIRMIZI)
yer(ax, 21.67, 36.93, "Navarin (1827)", dx=-6, dy=-12, renk=KIRMIZI)
yazi(ax, 25.0, 39.2, "Ege\nDenizi", egik=True, boyut=11)
yazi(ax, 30.0, 43.4, "Karadeniz", egik=True, boyut=11)
yazi(ax, 18.6, 38.2, "İyon\nDenizi", egik=True, boyut=10)
kaydet(fig, __file__)
