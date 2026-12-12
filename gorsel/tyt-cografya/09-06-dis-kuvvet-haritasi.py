import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de dış kuvvetlerin oluşturduğu bazı yer şekilleri (örnek yerler).
fig, ax = sekil(6.5, 3.4)
turkiye(ax, akarsular=True)
yer(ax, 29.12, 37.92, "Traverten", dx=5, dy=4)        # Pamukkale
yer(ax, 29.12, 36.55, "Lagün", dx=-5, dy=-4)          # Ölüdeniz
yer(ax, 34.83, 38.64, "Peribacası", dy=5)             # Kapadokya
yer(ax, 33.55, 37.72, "Kumul", dx=-5, dy=-4)          # Karapınar
yer(ax, 35.40, 36.75, "Delta", dy=-4)                 # Çukurova
yer(ax, 39.62, 41.00, "Heyelan set gölü", dx=-5, dy=-5)  # Sera Gölü (Trabzon)
yer(ax, 44.30, 39.70, "Takke buzulu", dx=-5, dy=-4)   # Ağrı Dağı
yazi(ax, 32.3, 42.25, "Karadeniz", egik=True)
yazi(ax, 31.5, 35.3, "Akdeniz", egik=True)
yazi(ax, 25.9, 38.6, "Ege\nDenizi", egik=True, boyut=11)
kaydet(fig, __file__)
