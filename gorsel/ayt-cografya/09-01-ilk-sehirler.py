import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# İlk yerleşmelerin ve şehirlerin ortaya çıktığı alanlar (MEBİ konu özeti).
fig, ax = sekil(6.5, 2.9)
harita(ax, -115, 125, 0, 52)
for b, e, ad, dx, dy in ((44.5, 33.0, "Mezopotamya", 0, 7), (31.2, 27.5, "Mısır", -5, -7),
                         (69.0, 27.0, "Hindistan", 0, -8), (112.0, 35.0, "Çin", 0, 7),
                         (-92.0, 18.0, "Orta Amerika", 0, 7)):
    yer(ax, b, e, ad, dx=dx, dy=dy)
yazi(ax, -40, 30, "Atlas\nOkyanusu", egik=True, boyut=11)
yazi(ax, 75, 8, "Hint Okyanusu", egik=True, boyut=11)
kaydet(fig, __file__)
