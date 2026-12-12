import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Avrupa ve Yakın Doğu'da savaşın ve diplomasinin önemli yerleri (sınır çizilmez, yalnızca noktalar)
fig, ax = sekil(6.5, 4.6)
harita(ax, -6, 50, 27, 57)
yer(ax, 21.0, 52.2, "Varşova", dx=6, dy=4, renk=KIRMIZI)
yer(ax, -0.6, 49.2, "Normandiya", dx=6, dy=-8, renk=YESIL)
yer(ax, 44.5, 48.7, "Stalingrad", dx=-8, dy=6, renk=YESIL)
yer(ax, 13.06, 52.39, "Potsdam", dx=-6, dy=6, renk=MAVI)
yer(ax, 34.16, 44.50, "Yalta", dx=6, dy=4, renk=MAVI)
yer(ax, 35.32, 37.0, "Adana", dx=6, dy=-6, renk=MAVI)
yer(ax, 31.24, 30.04, "Kahire", dx=6, dy=-6, renk=MAVI)
yazi(ax, 18, 34.5, "Akdeniz", egik=True)
yazi(ax, 34.5, 43.0, "Karadeniz", egik=True, boyut=11)
kaydet(fig, __file__)
