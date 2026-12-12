import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Tropikal siklonların oluştuğu kuşak (5°-20° K ve G) ve en çok etkilenen kıyılar.
fig, ax = sekil(6.5, 3.6)
harita(ax, -105, 160, -45, 48)
alan(ax, [(-105, 5), (160, 5), (160, 20), (-105, 20)], renk=KIRMIZI, alfa=0.16)
alan(ax, [(-105, -5), (160, -5), (160, -20), (-105, -20)], renk=KIRMIZI, alfa=0.16)
yazi(ax, -45, 12.5, "5°–20° K", boyut=11, renk=KIRMIZI)
yazi(ax, -45, -12.5, "5°–20° G", boyut=11, renk=KIRMIZI)
yazi(ax, -62, 40, "Orta Amerika ve\nABD'nin güneyi", boyut=11, isaret=(-88, 22))
yazi(ax, 112, 38, "Güneydoğu\nAsya", boyut=11, isaret=(105, 18))
yazi(ax, 130, -36, "Kuzey\nAvustralya", boyut=11, isaret=(132, -17))
yazi(ax, 60, -37, "Doğu Afrika\nkıyıları", boyut=11, isaret=(44, -17))
kaydet(fig, __file__)
