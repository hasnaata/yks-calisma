import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 4.6)
harita(ax, 35.5, 50.0, 30.0, 40.6, sinirlar=True, akarsular=True)
yazi(ax, 39.5, 39.6, "TÜRKİYE", boyut=12, renk=SOLUK)
yazi(ax, 39.3, 35.3, "SURİYE", boyut=12, renk=SOLUK)
yazi(ax, 42.3, 32.4, "IRAK", boyut=12, renk=SOLUK)
yazi(ax, 48.3, 35.5, "İRAN", boyut=12, renk=SOLUK)
yer(ax, 38.32, 37.48, "Atatürk Barajı", dx=-6, dy=-6, renk=MAVI, boyut=10.5)
yer(ax, 44.37, 33.31, "Bağdat", dx=-6, dy=-4, boyut=11)
yazi(ax, 40.9, 34.55, "Fırat", renk=AKARSU, boyut=11, egik=False, aci=-35)
yazi(ax, 43.9, 36.0, "Dicle", renk=AKARSU, boyut=11, aci=-55)
yazi(ax, 48.6, 31.0, "Basra Körfezi", egik=True, boyut=10, isaret=(48.6, 30.05))
kaydet(fig, __file__)
