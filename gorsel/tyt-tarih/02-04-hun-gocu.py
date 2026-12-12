import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Kavimler Göçü: Kuzey Hunlarının batıya göçü ve Hun baskısıyla Roma topraklarına giren kavimler.
# Devlet sınırı çizilmez; yalnızca yerler ve göç yönleri gösterilir.
fig, ax = sekil(6.5, 3.5)
harita(ax, -10, 95, 30, 60)
ok(ax, (88, 47), (52, 50), egri=0.15)                  # Orta Asya -> İtil
ok(ax, (48, 49), (30, 47), egri=0.1)         # İtil'i aşan Hunlar Karadeniz kuzeyine
ok(ax, (28, 47), (14, 44), egri=0.2, renk=SARI)         # Germen kavimleri batıya
yazi(ax, 80, 42.5, "Orta Asya", boyut=12)
yer(ax, 47.5, 47.5, "İtil Nehri", dx=6, dy=-6)
yazi(ax, 34, 43.2, "Karadeniz", egik=True, boyut=11)
yazi(ax, 51, 40.5, "Hazar\nDenizi", egik=True, boyut=10)
yer(ax, 12.5, 41.9, "Roma", dx=-6, dy=-6)
yer(ax, 28.97, 41.01, "İstanbul", dx=4, dy=-8)
yazi(ax, 20, 52.5, "Germenler,\nGotlar", renk=SARI, boyut=11)
yazi(ax, 68, 53.5, "Hunlar", renk=KIRMIZI, boyut=12)
kaydet(fig, __file__)
