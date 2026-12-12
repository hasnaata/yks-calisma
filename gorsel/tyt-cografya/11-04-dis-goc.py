import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'nin dış göçlerinden örnekler: 1923 mübadelesi (çift yönlü), 1960 sonrası Almanya'ya işçi göçü, 1989 Bulgaristan'dan göç.
fig, ax = sekil(6.5, 4.6)
harita(ax, 4, 46, 33, 56, sinirlar=True)
ok(ax, (32.0, 40.0), (10.5, 51.0), renk=MAVI, egri=-0.25)
ok(ax, (30.0, 38.2), (22.0, 38.4), renk=KIRMIZI, egri=-0.3)
ok(ax, (22.2, 40.0), (30.0, 39.4), renk=KIRMIZI, egri=-0.3)
ok(ax, (27.6, 42.3), (30.6, 40.6), renk=YESIL, egri=0.3)
yazi(ax, 35.5, 38.8, "Türkiye", boyut=12)
yazi(ax, 10.3, 52.4, "Almanya", boyut=12)
yazi(ax, 18.5, 39.6, "Yunanistan", boyut=11)
yazi(ax, 25.2, 42.9, "Bulgaristan", boyut=10.5, renk=YESIL)
yazi(ax, 26.0, 48.5, "1960 sonrası işçi göçü", boyut=11, renk=MAVI)
yazi(ax, 27.0, 35.6, "1923 mübadelesi", boyut=11, renk=KIRMIZI)
yazi(ax, 34.5, 44.2, "Karadeniz", egik=True, boyut=11)
yazi(ax, 14.0, 35.0, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
