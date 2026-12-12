import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Orta Asya kültür merkezlerinin yerleri (bugünkü sınırlar yok)
fig, ax = sekil(6.5, 3.8)
harita(ax, 45, 115, 33, 60, akarsular=True)
yer(ax, 58.4, 37.95, "Anav (Aşkabat yakını)")
yer(ax, 91.7, 53.7, "Minusinsk bölgesi")
yazi(ax, 88.5, 48.6, "Altay Dağları")
yazi(ax, 99.0, 51.2, "Sayan Dağları")
yazi(ax, 51.0, 41.5, "Hazar\nDenizi", egik=True)
yazi(ax, 96.5, 57.8, "Yenisey", egik=True)
yazi(ax, 103, 44.5, "Moğolistan\nbozkırları")
kaydet(fig, __file__)
