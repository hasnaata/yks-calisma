import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'yi etkileyen dört basınç merkezi: kışın etkili olanlar mavi, yazın etkili olanlar kırmızı.
fig, ax = sekil(6.5, 3.6)
turkiye(ax, kutu=(22.5, 47.5, 32.5, 44.5))
ok(ax, (24.0, 43.6), (29.0, 40.8), renk=MAVI, egri=-0.15)
yazi(ax, 26.6, 44.05, "İzlanda DAB (kış)", renk=MAVI, boyut=11)
ok(ax, (46.6, 43.2), (41.5, 40.2), renk=MAVI, egri=0.15)
yazi(ax, 43.6, 43.95, "Sibirya TYB (kış)", renk=MAVI, boyut=11)
ok(ax, (23.5, 34.0), (28.0, 37.4), renk=KIRMIZI, egri=0.15)
yazi(ax, 25.3, 33.2, "Asor DYB (yaz)", renk=KIRMIZI, boyut=11)
ok(ax, (46.8, 33.6), (41.0, 37.3), renk=KIRMIZI, egri=-0.15)
yazi(ax, 44.6, 33.0, "Basra TAB (yaz)", renk=KIRMIZI, boyut=11)
yazi(ax, 34.5, 43.0, "Karadeniz", egik=True, boyut=11)
yazi(ax, 33.0, 34.6, "Akdeniz", egik=True, boyut=11)
kaydet(fig, __file__)
