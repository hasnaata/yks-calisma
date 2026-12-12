import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# İlk medeniyetlerin kurulduğu alanlar (MEBİ konu özeti). Bugünkü sınırlar çizilmez; yalnızca nokta.
fig, ax = sekil(6.5, 3.4)
harita(ax, -115, 125, -25, 52)
for b, e, ad, dx, dy in ((44.5, 33.0, "Mezopotamya", 6, 2), (31.2, 26.5, "Mısır", -5, -7),
                         (18.0, 39.0, "Akdeniz", -6, 4), (75.0, 26.0, "Hint", 0, -8),
                         (112.0, 35.0, "Çin", 0, 7), (-99.1, 19.4, "Aztek", -6, -4),
                         (-89.0, 20.5, "Maya", 6, 4), (-72.0, -13.5, "İnka", 6, 0)):
    yer(ax, b, e, ad, dx=dx, dy=dy, boyut=11)
yazi(ax, -40, 25, "Atlas\nOkyanusu", egik=True, boyut=11)
yazi(ax, 75, 0, "Hint Okyanusu", egik=True, boyut=11)
yazi(ax, -105, -10, "Büyük\nOkyanus", egik=True, boyut=11)
kaydet(fig, __file__)
