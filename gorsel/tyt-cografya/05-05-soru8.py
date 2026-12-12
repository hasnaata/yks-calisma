import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 8: numaralı beş yer.
fig, ax = sekil(6.5, 3.0)
harita(ax, -170, 180, -58, 84)
for ad, b, e in (("I", -62, -4), ("II", -100, 55), ("III", 15, 22), ("IV", 0, 49), ("V", 133, -15)):
    numara(ax, b, e, ad)
kaydet(fig, __file__)
