import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Balkan Savaşları: Londra (1913) Midye-Enez hattı ve İstanbul Antlaşması (1913) Meriç sınırı.
# Devlet sınırı çizilmez; iki hat yalnızca antlaşma metnindeki noktalarla gösterilir.
fig, ax = sekil(6.5, 4.4)
harita(ax, 24.6, 30.2, 39.6, 42.6, akarsular=True)
ax.plot([28.10, 26.05], [41.62, 40.73], "--", color=KIRMIZI, lw=2.2, zorder=6)
yer(ax, 28.10, 41.62, "Midye", dx=5, dy=4, renk=KIRMIZI)
yer(ax, 26.05, 40.73, "Enez", dx=-8, dy=-14, renk=KIRMIZI)
yer(ax, 26.56, 41.68, "Edirne", dx=-6, dy=3, renk=MAVI)
yer(ax, 27.22, 41.74, "Kırklareli", dx=5, dy=4, renk=MAVI)
yer(ax, 26.50, 41.36, "Dimetoka", dx=-6, dy=-3, renk=MAVI)
yer(ax, 28.97, 41.01, "İstanbul", dx=4, dy=-14)
yazi(ax, 27.6, 40.85, "Midye-Enez\nhattı (Londra)", renk=KIRMIZI, boyut=10)
yazi(ax, 25.75, 41.95, "Meriç", renk=MAVI, boyut=10, egik=True)
yazi(ax, 25.2, 40.1, "Ege\nDenizi", egik=True, boyut=11)
yazi(ax, 29.6, 42.2, "Karadeniz", egik=True, boyut=11)
kaydet(fig, __file__)
