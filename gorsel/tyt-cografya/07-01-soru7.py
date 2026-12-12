import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: I Şanlıurfa, II Trabzon, III Konya, IV Erzurum, V Kocaeli Yarımadası.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad in ((38.80, 37.20, "I"), (39.72, 40.85, "II"), (32.50, 37.90, "III"), (41.27, 39.90, "IV"), (29.70, 40.95, "V")):
    numara(ax, b, e, ad)
yazi(ax, 33.5, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
