import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# İlk Çağ'ın tüccar toplulukları: Asur, Fenike, Lidya, Soğd merkezleri ve ticaret yönleri (sınır çizilmez)
fig, ax = sekil(6.5, 3.3)
harita(ax, 5, 72, 28, 47)
yer(ax, 43.26, 35.46, "Asur", dx=4, dy=-10)
yer(ax, 35.48, 38.85, "Kaniş (Kültepe)", dx=0, dy=8)
yer(ax, 35.20, 33.27, "Sur", dx=-5, dy=-6)
yer(ax, 10.32, 36.85, "Kartaca", dx=0, dy=7)
yer(ax, 28.04, 38.49, "Sard", dx=-5, dy=-6)
yer(ax, 66.96, 39.65, "Semerkant (Soğd)", dx=0, dy=-10)
ok(ax, (43.0, 35.8), (36.1, 38.6), egri=0.25, renk=MAVI)
ok(ax, (34.6, 33.3), (11.2, 36.6), egri=-0.12)
ok(ax, (66.2, 39.4), (46.0, 36.8), egri=-0.15, renk=YESIL)
yazi(ax, 19.0, 33.0, "Akdeniz", egik=True, boyut=11)
yazi(ax, 50.6, 42.6, "Hazar\nDenizi", egik=True, boyut=10)
kaydet(fig, __file__)
