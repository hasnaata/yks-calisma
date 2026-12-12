import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Balkanlarda toprak kayıpları: yerler ve kopuş yılları. Devlet sınırı çizilmez; yalnızca yerler gösterilir.
fig, ax = sekil(6.5, 4.6)
harita(ax, 13, 33, 34.5, 46)
yer(ax, 20.46, 44.82, "Belgrad\n(Sırbistan) 1878", dx=5, dy=2, renk=MAVI)
yer(ax, 18.41, 43.86, "Saraybosna\n1878, 1908", dx=-8, dy=-6, renk=KIRMIZI)
yer(ax, 23.32, 42.70, "Sofya\n(Bulgaristan) 1908", dx=5, dy=2, renk=MAVI)
yer(ax, 19.82, 41.33, "Arnavutluk\n1912", dx=-8, dy=-8, renk=MAVI)
yer(ax, 22.94, 40.64, "Selanik", dx=5, dy=-12)
yer(ax, 28.97, 41.01, "İstanbul", dx=5, dy=-12)
yer(ax, 24.02, 35.31, "Girit 1908", dx=6, dy=4, renk=KIRMIZI)
yazi(ax, 25.3, 38.6, "Ege\nDenizi", egik=True, boyut=11)
yazi(ax, 31.5, 43.6, "Karadeniz", egik=True, boyut=11)
yazi(ax, 18.0, 37.2, "İyon\nDenizi", egik=True, boyut=11)
kaydet(fig, __file__)
