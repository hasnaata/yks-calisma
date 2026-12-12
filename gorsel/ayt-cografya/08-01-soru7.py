import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: numaralı beş yer (deprem riski yorumu).
fig, ax = sekil(6.5, 3.4)
dunya(ax)
for b, e, ad in ((139, 36, "I"), (-19, 64.5, "II"), (-50, -12, "III"), (35, 39, "IV"), (134, -25, "V")):
    numara(ax, b, e, ad)
kaydet(fig, __file__)
