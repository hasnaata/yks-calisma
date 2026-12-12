import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Cumhuriyet sonrası halk şairlerinin doğduğu iller ve Âşıklar Bayramı'nın düzenlendiği iki şehir
fig, ax = sekil(6.5, 3.9)
turkiye(ax, kutu=(30.0, 45.0, 35.6, 42.4))
yer(ax, 37.02, 39.75, "Sivas: Veysel, Ali İzzet", renk=KIRMIZI, dx=-6, dy=6, boyut=11)
yer(ax, 32.49, 37.87, "Konya", renk=KIRMIZI, dx=-6, dy=-5, boyut=11)
yer(ax, 43.10, 40.60, "Kars: Çobanoğlu,\nTaşlıova", dx=-6, dy=6, boyut=11)
yer(ax, 39.50, 39.75, "Erzincan: Daimi", dx=5, dy=-6, boyut=11)
yer(ax, 34.17, 39.15, "Kırşehir: Neşet Ertaş", dx=-6, dy=-6, boyut=11)
yer(ax, 36.93, 37.58, "Kahramanmaraş: Mahzuni", dx=6, dy=-2, boyut=11)
yer(ax, 36.25, 37.07, "Osmaniye: Feymani", dx=7, dy=-10, boyut=11)
yazi(ax, 38.0, 41.95, "Karadeniz", egik=True, boyut=11)
yazi(ax, 32.6, 35.95, "Akdeniz", egik=True, boyut=11)
ax.text(0.99, 0.02, "Kırmızı nokta: Âşıklar Bayramı", transform=ax.transAxes, ha="right", va="bottom",
        fontsize=11, color=KIRMIZI, path_effects=HALE)
kaydet(fig, __file__)
