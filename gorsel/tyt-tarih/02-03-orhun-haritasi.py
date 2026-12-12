import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Orhun vadisi, Uygurların 840 sonrası göç yönleri (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 3.8)
harita(ax, 75, 115, 33, 56, akarsular=True)
yer(ax, 102.7, 47.4, "Ötüken ve Karabalgasun\n(Orhun vadisi)", dx=-6, dy=8)
yer(ax, 100.45, 38.93, "Kansu", dy=-14)
yer(ax, 89.19, 42.95, "Turfan", dy=-14)
yazi(ax, 107.5, 51.8, "Selenga", egik=True)
ok(ax, (102.0, 46.3), (100.8, 40.0), egri=0.15)
ok(ax, (101.0, 46.8), (90.2, 43.6), egri=0.2)
yazi(ax, 94.5, 47.2, "840 göçü", renk=KIRMIZI, boyut=11)
kaydet(fig, __file__)
