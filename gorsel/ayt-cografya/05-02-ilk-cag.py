import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.4)
harita(ax, 25.8, 45, 35.6, 42.6, akarsular=True)
for b, e, ad, dx, dy in ((43.33, 38.50, "Tuşpa\n(Urartular)", -5, 5), (34.62, 40.02, "Hattuşa\n(Hititler)", 5, 4),
                         (31.99, 39.65, "Gordion\n(Frigler)", -5, 5), (28.04, 38.49, "Sard\n(Lidyalılar)", 5, 4),
                         (27.28, 37.53, "Milet\n(İyonlar)", 5, -4)):
    yer(ax, b, e, ad, dx=dx, dy=dy)
yazi(ax, 34.5, 42.1, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.95, "Akdeniz", egik=True)
yazi(ax, 26.7, 39.4, "Ege\nDenizi", egik=True, boyut=11)
kaydet(fig, __file__)
