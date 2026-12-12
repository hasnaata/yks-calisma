import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'nin göreceli konumu: Asya, Avrupa ve Afrika'nın birbirine en çok yaklaştığı yer; boğazlar ve Orta Doğu.
fig, ax = sekil(6.5, 4.4)
turkiye(ax, kutu=(5.0, 62.0, 18.0, 55.0))
yazi(ax, 18, 49, "AVRUPA", boyut=13)
yazi(ax, 52, 47, "ASYA", boyut=13)
yazi(ax, 20, 25, "AFRİKA", boyut=13)
yazi(ax, 44, 28, "Orta Doğu", boyut=12, renk=SARI)
yazi(ax, 35, 44, "Karadeniz", egik=True)
yazi(ax, 19, 34.5, "Akdeniz", egik=True)
yazi(ax, 52, 41.5, "Hazar\nDenizi", egik=True, boyut=11)
yazi(ax, 21.5, 43.6, "Boğazlar", boyut=11, renk=KIRMIZI, isaret=(28.6, 40.7))
kaydet(fig, __file__)
