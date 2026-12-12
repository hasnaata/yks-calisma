import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: I İzmir, II Sinop, III Van, IV Ankara, V Hatay (yaklaşık konumlar)
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad in ((27.14, 38.42, "I"), (35.15, 42.02, "II"), (43.38, 38.50, "III"), (32.85, 39.93, "IV"), (36.20, 36.20, "V")):
    numara(ax, b, e, ad)
kaydet(fig, __file__)
