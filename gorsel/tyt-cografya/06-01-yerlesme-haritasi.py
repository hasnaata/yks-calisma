import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Yerleşmenin seyrek olduğu yöreler (numaralı) ve verimli ovalardaki yoğun yerleşme merkezleri (noktalı).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
for b, e, ad, dx, dy in ((29.06, 40.19, "Bursa", 6, 4), (27.14, 38.42, "İzmir", 6, -4), (35.32, 37.00, "Adana", 6, 4),
                         (36.33, 41.29, "Samsun", 6, -4), (38.31, 38.35, "Malatya", 6, 4)):
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=YESIL)
for b, e, ad in ((26.75, 39.85, "1"), (28.30, 37.10, "2"), (30.05, 36.65, "3"), (33.00, 36.75, "4"), (33.40, 38.75, "5")):
    numara(ax, b, e, ad, renk=KIRMIZI)
yazi(ax, 34.5, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
