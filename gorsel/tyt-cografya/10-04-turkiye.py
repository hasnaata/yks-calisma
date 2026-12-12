import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de beş yörenin baskın doğal bitki örtüsü (örnek noktalar).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yer(ax, 40.52, 41.02, "Rize: orman", dx=-6, dy=6, renk=YESIL)
yer(ax, 30.70, 36.90, "Antalya: maki", dx=4, dy=-16, renk=KIRMIZI)
yer(ax, 32.48, 37.87, "Konya: step", dx=6, dy=5, renk=SARI)
yer(ax, 43.10, 40.60, "Kars: çayır", dx=-4, dy=-14, renk=MAVI)
yer(ax, 38.79, 37.16, "Şanlıurfa: step", dx=6, dy=-8, renk=SARI)
yazi(ax, 34.5, 42.3, "Karadeniz", egik=True)
yazi(ax, 34.0, 35.0, "Akdeniz", egik=True)
kaydet(fig, __file__)
