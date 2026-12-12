import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Batı Anadolu'da yaşamış filozofların kentleri (antik adlar; bugünkü sınırlar yok)
fig, ax = sekil(6.5, 4.4)
harita(ax, 22.6, 31.6, 35.9, 40.6)
yer(ax, 23.73, 37.98, "Atina", dx=-6, dy=4, renk=SOLUK, boyut=11)
yer(ax, 26.34, 39.49, "Assos\nAristoteles", dx=6, dy=2, boyut=11)
yer(ax, 26.77, 38.36, "Klazomenai\nAnaksagoras", dx=-6, dy=2, boyut=11)
yer(ax, 27.34, 37.94, "Efes\nHerakleitos", dx=6, dy=3, boyut=11)
yer(ax, 27.28, 37.53, "Milet\nThales, Anaksimandros,\nAnaksimenes", dx=6, dy=-3, boyut=11)
yer(ax, 29.12, 37.93, "Hierapolis\nEpiktetos", dx=6, dy=3, boyut=11)
yazi(ax, 25.0, 36.6, "Ege Denizi", egik=True, boyut=11)
yazi(ax, 29.3, 39.6, "ANADOLU", boyut=11, renk=SOLUK)
kaydet(fig, __file__)
