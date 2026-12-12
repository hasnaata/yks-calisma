import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Malazgirt'ten sonra kurulan ilk Türk beyliklerinin merkezleri ve Türkiye Selçuklularının ilk merkezi İznik
# (sınır çizilmez; yalnızca merkez şehirler)
fig, ax = sekil(6.5, 3.5)
harita(ax, 25.5, 45.5, 35.2, 42.4)
yer(ax, 41.27, 39.90, "Saltuklular\n(Erzurum)", dx=4, dy=-8, renk=MAVI)
yer(ax, 39.49, 39.75, "Mengücekliler\n(Erzincan)", dx=0, dy=8, renk=MAVI)
yer(ax, 37.02, 39.75, "Danişmentliler\n(Sivas)", dx=-6, dy=4, renk=MAVI)
yer(ax, 40.73, 37.31, "Artuklular\n(Mardin)", dx=0, dy=-8, renk=MAVI)
yer(ax, 27.14, 38.42, "Çaka Beyliği\n(İzmir)", dx=4, dy=-8, renk=MAVI)
yer(ax, 29.72, 40.43, "Türkiye Selçuklu\n(İznik)", dx=0, dy=-8, renk=KIRMIZI)
yazi(ax, 33.0, 41.95, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.8, "Akdeniz", egik=True)
kaydet(fig, __file__)
