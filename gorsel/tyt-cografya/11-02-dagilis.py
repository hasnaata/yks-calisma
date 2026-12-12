import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Dünyada yoğun (kırmızı) ve seyrek (mavi) nüfuslu başlıca alanlar; konumlar yaklaşık.
fig, ax = sekil(6.5, 3.6)
dunya(ax)
for b, e, ad in ((105, 20, "Güneydoğu\nAsya"), (12, 50, "Avrupa"), (-80, 38, "ABD'nin\ndoğusu"), (31, 26, "Nil Vadisi")):
    yer(ax, b, e, "", renk=KIRMIZI)
yazi(ax, 138, 22, "Güneydoğu\nAsya", renk=KIRMIZI, boyut=10)
yazi(ax, 12, 60, "Avrupa", renk=KIRMIZI, boyut=10)
yazi(ax, -55, 33, "ABD'nin\ndoğusu", renk=KIRMIZI, boyut=10)
yazi(ax, 41, 20, "Nil", renk=KIRMIZI, boyut=10)
for b, e, ad, dx, dy in ((100, 64, "Sibirya", 0, 0), (12, 22, "Sahra", 0, 0), (-62, -4, "Amazon", 0, 0), (-40, 72, "Grönland", 0, 0)):
    yazi(ax, b, e, ad, renk=MAVI, boyut=10)
kaydet(fig, __file__)
