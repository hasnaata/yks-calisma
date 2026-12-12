import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 10: numaralı beş il (Ordu, Rize, Konya, Muğla, Şanlıurfa).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad in ((37.88, 40.98, "I"), (40.52, 41.02, "II"), (32.48, 37.87, "III"), (28.36, 37.22, "IV"), (38.79, 37.16, "V")):
    numara(ax, b, e, ad, renk=MAVI)
yazi(ax, 33.5, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
