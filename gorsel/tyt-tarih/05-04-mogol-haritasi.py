import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Moğol istilası döneminde Anadolu'daki savaş yerleri ve yağmalanan şehirler (sınır çizilmez)
fig, ax = sekil(6.5, 3.6)
harita(ax, 30.5, 45.5, 35.6, 42.2)
ok(ax, (45.2, 40.6), (41.6, 40.0), renk=KIRMIZI)
yazi(ax, 43.6, 41.0, "Moğollar", renk=KIRMIZI, boyut=11)
yer(ax, 41.27, 39.90, "Erzurum", dx=0, dy=7)
yer(ax, 39.49, 39.75, "Yassıçemen 1230", dx=0, dy=-7, renk=MAVI)
yer(ax, 38.30, 40.15, "Kösedağ 1243", dx=0, dy=7, renk=KIRMIZI)
yer(ax, 37.02, 39.75, "Sivas", dx=-6, dy=0)
yer(ax, 35.48, 38.73, "Kayseri", dx=-6, dy=0)
yer(ax, 37.19, 38.20, "Elbistan 1277", dx=0, dy=-7, renk=YESIL)
yer(ax, 32.49, 37.87, "Konya", dx=0, dy=-7, renk=MAVI)
yazi(ax, 35.0, 41.8, "Karadeniz", egik=True)
kaydet(fig, __file__)
