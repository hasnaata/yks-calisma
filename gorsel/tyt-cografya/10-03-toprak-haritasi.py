import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de bazı toprak türlerinin görüldüğü örnek yerler (MEBİ konu özeti).
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yer(ax, 30.70, 36.90, "Terra rossa", dx=-5, dy=-5, renk=KIRMIZI)        # Antalya kıyısı
yer(ax, 39.72, 40.95, "Kahverengi orman", dx=-5, dy=6, renk=YESIL)      # Doğu Karadeniz kıyısı
yer(ax, 42.60, 40.35, "Çernezyom", dx=0, dy=-9)                         # Erzurum-Kars Platosu
yer(ax, 32.50, 38.00, "Kahverengi step", dx=0, dy=-9, renk=SARI)       # Konya
yer(ax, 35.40, 36.85, "Alüvyal", dx=6, dy=5, renk=MAVI)               # Çukurova
yer(ax, 30.25, 37.72, "Halomorfik", dx=-5, dy=5)                        # Burdur Gölü kıyısı
yazi(ax, 33.0, 42.25, "Karadeniz", egik=True)
yazi(ax, 32.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
