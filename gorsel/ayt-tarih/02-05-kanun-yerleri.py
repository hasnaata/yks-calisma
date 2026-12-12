import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# İlk Çağ'da hukuk kurallarının ortaya çıktığı merkezler (sınır çizilmez; yalnızca nokta)
fig, ax = sekil(6.5, 3.9)
harita(ax, 26, 52, 26, 43)
yer(ax, 46.4, 31.4, "Lagaş (Urkagina)", dx=-6, dy=-10)
yer(ax, 44.42, 32.54, "Babil (Hammurabi)", dx=-8, dy=6)
yer(ax, 34.61, 40.02, "Hattuşa (Hititler)", dx=0, dy=6)
yer(ax, 33.97, 28.54, "Sina Dağı (On Emir)", dx=6, dy=-4)
yazi(ax, 30.0, 34.3, "Akdeniz", egik=True, boyut=11)
yazi(ax, 35.0, 42.6, "Karadeniz", egik=True, boyut=11)
kaydet(fig, __file__)
