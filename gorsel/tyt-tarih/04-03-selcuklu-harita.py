import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Büyük Selçuklu Devleti'nin kuruluşundan yıkılışına önemli yerler (sınır çizilmez; yalnızca nokta)
fig, ax = sekil(6.5, 4.1)
harita(ax, 37, 70, 27.5, 47)
yer(ax, 63.0, 44.8, "Cend", dx=7, dy=0)
yer(ax, 61.7, 37.4, "Dandanakan 1040", dx=0, dy=-8)
yer(ax, 44.4, 33.3, "Bağdat 1055", dx=-6, dy=-6)
yer(ax, 51.7, 32.65, "İsfahan", dx=7, dy=0)
yer(ax, 42.5, 39.1, "Malazgirt 1071", dx=2, dy=-9)
yer(ax, 66.9, 39.9, "Katvan 1141", dx=-6, dy=8)
yazi(ax, 50.8, 41.5, "Hazar\nDenizi", egik=True, boyut=11)
yazi(ax, 50.5, 28.3, "Basra Körfezi", egik=True, boyut=11)
kaydet(fig, __file__)
