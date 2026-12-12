import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'nin başlıca akarsuları ve döküldükleri yerler (yaklaşık konumlu etiketler).
fig, ax = sekil(6.5, 3.4)
turkiye(ax, akarsular=True)
def ad(b, e, metin, **kw): yazi(ax, b, e, metin, renk=AKARSU, boyut=11, **kw)
ad(34.2, 40.95, "Kızılırmak")
ad(30.9, 40.05, "Sakarya")
ad(38.5, 38.55, "Fırat")
ad(41.6, 37.75, "Dicle")
ad(27.75, 38.85, "Gediz")
ad(35.0, 37.75, "Seyhan")
ad(41.4, 40.95, "Çoruh")
ad(43.6, 40.25, "Aras")
yazi(ax, 33.0, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
