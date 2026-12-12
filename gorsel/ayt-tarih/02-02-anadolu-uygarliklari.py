import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# İlk Çağ Anadolu uygarlıklarının merkezleri ve Kadeş (sınır çizilmez; yalnızca nokta)
fig, ax = sekil(6.5, 3.7)
harita(ax, 25.5, 45.0, 33.6, 42.6)
yer(ax, 34.62, 40.02, "Hattuşaş (Hitit)", dx=0, dy=8)
yer(ax, 31.99, 39.65, "Gordion (Frig)", dx=-6, dy=5)
yer(ax, 28.04, 38.49, "Sard (Lidya)", dx=0, dy=-9)
yer(ax, 43.33, 38.50, "Tuşpa (Urartu)", dx=-6, dy=7)
yer(ax, 36.51, 34.56, "Kadeş", dx=6, dy=-3)
yazi(ax, 34.5, 42.1, "Karadeniz", egik=True, boyut=11)
yazi(ax, 31.0, 34.6, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
