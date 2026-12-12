import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Soru 8: numaralı beş nokta. I 55K 100B, II 10G 50B, III 39K 33D, IV 12K 78D, V 28G 135D
fig, ax = sekil(6.5, 3.9)
harita(ax, -180, 180, -78, 84)
for d, ad, r in ((66.55, "66°33' K", YESIL), (23.45, "23°27' K", SARI), (0, "0°", KIRMIZI),
                 (-23.45, "23°27' G", SARI), (-66.55, "66°33' G", YESIL)):
    enlem(ax, d, ad, renk=r)
boylam(ax, 0, "0°", renk=MAVI)
for b, e, ad in ((-100, 55, "I"), (-50, -10, "II"), (33, 39, "III"), (78, 12, "IV"), (135, -28, "V")):
    numara(ax, b, e, ad)
kaydet(fig, __file__)
