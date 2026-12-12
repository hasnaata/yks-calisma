import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Mondros Ateşkesi: imza yeri (Limni, Mondros limanı), ilk işgal edilen yer (Musul) ve Vilayet-i Sitte merkezleri.
# Devlet sınırı çizilmez; yalnızca yerler gösterilir.
fig, ax = sekil(6.5, 4.2)
harita(ax, 24, 46, 34.5, 42.5)
yer(ax, 25.24, 39.88, "Mondros (Limni)", dx=6, dy=4, renk=MAVI)
yer(ax, 28.97, 41.01, "İstanbul", dx=5, dy=4)
yer(ax, 43.13, 36.34, "Musul", dx=6, dy=-4, renk=KIRMIZI)
for b, e, ad, dx, dy in [(41.27, 39.90, "Erzurum", 5, 4), (43.38, 38.50, "Van", 5, 4), (42.11, 38.40, "Bitlis", 5, -10),
                         (37.02, 39.75, "Sivas", -6, 4), (39.22, 38.67, "Elazığ", -5, 5), (40.23, 37.91, "Diyarbakır", -6, -10)]:
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=SARI)
yazi(ax, 34.5, 42.1, "Karadeniz", egik=True, boyut=11)
yazi(ax, 29.5, 35.3, "Akdeniz", egik=True, boyut=11)
yazi(ax, 25.3, 37.4, "Ege\nDenizi", egik=True, boyut=10)
kaydet(fig, __file__)
