import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Bazı tarım ürünlerinin en çok yetiştirildiği illerden örnekler (MEBİ konu özeti 68c1b8db10)
fig, ax = sekil(6.5, 3.5)
turkiye(ax)
yer(ax, 40.52, 41.02, "Rize: çay", dx=0, dy=7, boyut=10)
yer(ax, 37.88, 40.98, "Ordu: fındık", dx=0, dy=-8, boyut=10)
yer(ax, 26.56, 41.68, "Edirne: çeltik", dx=6, dy=-2, boyut=10)
yer(ax, 27.43, 38.61, "Manisa: zeytin, üzüm", dx=6, dy=3, boyut=10)
yer(ax, 32.49, 37.87, "Konya: buğday", dx=0, dy=7, boyut=10)
yer(ax, 35.32, 37.00, "Adana: turunçgil", dx=-6, dy=-6, boyut=10)
yer(ax, 37.38, 37.07, "Gaziantep: Antep fıstığı", dx=6, dy=-8, boyut=10)
yer(ax, 38.79, 37.16, "Şanlıurfa: pamuk", dx=6, dy=4, boyut=10)
yazi(ax, 34.0, 42.3, "Karadeniz", egik=True, boyut=11)
yazi(ax, 30.5, 35.3, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
