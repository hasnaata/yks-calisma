import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Fatih döneminin stratejik fetihleri (nokta ve etiket; devlet sınırı çizilmez)
fig, ax = sekil(6.5, 3.9)
harita(ax, 20.5, 42.5, 35.5, 47.0)
yer(ax, 28.98, 41.01, "İstanbul", dx=-5, dy=-5)
yer(ax, 32.39, 41.75, "Amasra", dx=0, dy=-7)
yer(ax, 35.15, 42.03, "Sinop", dx=0, dy=7)
yer(ax, 39.72, 41.00, "Trabzon", dx=-5, dy=5)
yer(ax, 35.38, 45.03, "Kırım (Kefe)", dx=0, dy=7)
yer(ax, 39.49, 39.75, "Otlukbeli", dx=0, dy=-7)
yer(ax, 22.4, 37.55, "Mora", dx=6, dy=0)
yazi(ax, 34.0, 43.6, "Karadeniz", egik=True)
yazi(ax, 25.0, 37.0, "Ege", egik=True)
kaydet(fig, __file__)
