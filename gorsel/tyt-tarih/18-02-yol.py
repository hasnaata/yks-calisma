import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Mustafa Kemal'in Samsun'dan Ankara'ya yolu (1919). Devlet sınırı çizilmez.
fig, ax = sekil(6.5, 2.9)
harita(ax, 28.3, 42.3, 38.5, 42.3)
duraklar = [(36.33, 41.29), (35.66, 40.97), (35.83, 40.65), (41.27, 39.90), (37.02, 39.75), (32.85, 39.93)]
ok(ax, (29.2, 41.2), (36.1, 41.4), renk=SOLUK, egri=-0.12)
for a, b in zip(duraklar, duraklar[1:]):
    ok(ax, a, b, renk=KIRMIZI, egri=0.0)
yer(ax, 28.97, 41.01, "İstanbul", dx=4, dy=-8)
yer(ax, 36.33, 41.29, "Samsun", dx=5, dy=4, renk=KIRMIZI)
yer(ax, 35.66, 40.97, "Havza", dx=-6, dy=3)
yer(ax, 35.83, 40.65, "Amasya", dx=-6, dy=-5)
yer(ax, 41.27, 39.90, "Erzurum", dx=-6, dy=8)
yer(ax, 37.02, 39.75, "Sivas", dx=-4, dy=-8)
yer(ax, 32.85, 39.93, "Ankara", dx=-4, dy=7)
yazi(ax, 39.0, 41.85, "Karadeniz", egik=True, boyut=11)
yazi(ax, 32.6, 42.05, "Bandırma Vapuru", renk=SOLUK, boyut=9)
kaydet(fig, __file__)
