import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Bugünkü sınırlarla Türkiye ve 1991'de bağımsızlığını ilan eden beş Türk cumhuriyeti
fig, ax = sekil(6.5, 3.6)
harita(ax, 26, 82, 35, 54, sinirlar=True)
yazi(ax, 34.5, 38.9, "Türkiye", renk=KIRMIZI, boyut=12)
yazi(ax, 44.0, 36.6, "Azerbaycan", renk=MAVI, boyut=11, isaret=(47.8, 40.4))
yazi(ax, 58.8, 39.3, "Türkmenistan", renk=MAVI, boyut=11)
yazi(ax, 63.2, 42.4, "Özbekistan", renk=MAVI, boyut=11)
yazi(ax, 75.0, 41.4, "Kırgızistan", renk=MAVI, boyut=11)
yazi(ax, 68.0, 48.5, "Kazakistan", renk=MAVI, boyut=13)
yazi(ax, 50.6, 45.6, "Hazar\nDenizi", egik=True, boyut=10)
yazi(ax, 34.5, 43.2, "Karadeniz", egik=True, boyut=10)
kaydet(fig, __file__)
