import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Planlama bölgelerinin yaklaşık yeri; sınırlar çizilmedi, yalnızca bölgenin merkez kesimine ad yazıldı.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yazi(ax, 39.6, 37.55, "GAP", renk=KIRMIZI, boyut=13)
yazi(ax, 42.0, 39.4, "DAP", renk=KIRMIZI, boyut=13)
yazi(ax, 39.2, 40.6, "DOKAP", renk=KIRMIZI, boyut=13)
yazi(ax, 33.0, 38.0, "KOP", renk=KIRMIZI, boyut=13)
yazi(ax, 33.5, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
