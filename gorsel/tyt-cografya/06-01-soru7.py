import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: numaralı yerler. I Çukurova (Adana), II Taşeli Platosu, III Bursa Ovası, IV Samsun (Bafra-Çarşamba), V Malatya Ovası.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad in ((35.35, 36.95, "I"), (33.00, 36.75, "II"), (29.20, 40.15, "III"), (36.30, 41.15, "IV"), (38.30, 38.40, "V")):
    numara(ax, b, e, ad)
yazi(ax, 33.5, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
