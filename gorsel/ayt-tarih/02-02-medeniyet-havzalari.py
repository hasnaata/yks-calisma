import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Mezopotamya, Mısır, Doğu Akdeniz ve Yunan medeniyetlerinin merkezleri (sınır çizilmez; yalnızca nokta)
fig, ax = sekil(6.5, 4.6)
harita(ax, 20, 50, 26, 40, akarsular=True)
yer(ax, 23.73, 37.98, "Atina", dx=0, dy=8)
yer(ax, 35.20, 33.27, "Sur (Fenike)", dx=-6, dy=4)
yer(ax, 35.23, 31.78, "Kudüs", dx=-6, dy=-4)
yer(ax, 31.25, 29.85, "Memfis (Mısır)", dx=-6, dy=-6)
yer(ax, 43.15, 36.36, "Ninova (Asur)", dx=6, dy=4)
yer(ax, 44.42, 32.54, "Babil", dx=6, dy=2)
yer(ax, 46.10, 30.96, "Ur (Sümer)", dx=-6, dy=-6)
yazi(ax, 26.5, 33.3, "Akdeniz", egik=True, boyut=11)
yazi(ax, 31.0, 27.2, "Nil", egik=True, boyut=10)
kaydet(fig, __file__)
