import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de fonksiyonlarına göre şehir örnekleri (MEBİ özetindeki tablodan)
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yer(ax, 32.85, 39.93, "Ankara: idari", dx=0, dy=-6)
yer(ax, 31.79, 41.45, "Zonguldak: maden", dx=0, dy=6)
yer(ax, 29.92, 40.77, "Kocaeli: sanayi", dx=-4, dy=-6)
yer(ax, 34.64, 36.80, "Mersin: liman", dx=2, dy=-6)
yer(ax, 30.70, 36.89, "Antalya: turizm", dx=0, dy=-6)
yer(ax, 41.82, 41.18, "Murgul: maden", dx=0, dy=6)
yer(ax, 39.49, 39.75, "Erzincan: askerî", dx=0, dy=-6)
kaydet(fig, __file__)
