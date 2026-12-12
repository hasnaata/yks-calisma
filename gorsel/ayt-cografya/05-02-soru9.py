import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.4)
harita(ax, 25.8, 45, 35.6, 42.6, akarsular=True)
for b, e, ad in ((28.04, 38.49, "I"), (27.28, 37.53, "II"), (31.99, 39.65, "III"), (34.62, 40.02, "IV"), (43.33, 38.50, "V")):
    numara(ax, b, e, ad)
yazi(ax, 34.5, 42.1, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.95, "Akdeniz", egik=True)
kaydet(fig, __file__)
