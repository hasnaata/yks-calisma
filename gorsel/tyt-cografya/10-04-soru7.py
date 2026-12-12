import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 7: numaralı beş yer. I Sinop kıyısı, II Bodrum Yarımadası, III Ankara, IV Sarıkamış, V Mardin.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad in ((35.15, 42.02, "I"), (27.43, 37.04, "II"), (32.85, 39.93, "III"), (42.59, 40.33, "IV"), (40.73, 37.31, "V")):
    numara(ax, b, e, ad)
yazi(ax, 34.5, 42.6, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
