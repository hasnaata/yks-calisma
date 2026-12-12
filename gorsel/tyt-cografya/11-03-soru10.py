import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 10: seyrek nüfuslu beş yöre (numaralı).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad in ((41.80, 40.40, "I"), (33.10, 36.55, "II"), (33.45, 38.75, "III"), (33.70, 41.55, "IV"), (43.75, 37.55, "V")):
    numara(ax, b, e, ad, renk=KIRMIZI)
yazi(ax, 36.8, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
