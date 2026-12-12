import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de felsefe bölümlerinin kurulduğu bazı şehirler (derste geçenler)
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
yer(ax, 28.96, 41.01, "İstanbul (1933)")
yer(ax, 35.32, 37.00, "Adana (1990)")
yer(ax, 34.64, 36.81, "Mersin (1994)", dx=-10, dy=-14)
yer(ax, 37.02, 39.75, "Sivas (2000)")
yazi(ax, 34.5, 42.4, "Karadeniz", egik=True)
yazi(ax, 31.0, 34.6, "Akdeniz", egik=True)
kaydet(fig, __file__)
