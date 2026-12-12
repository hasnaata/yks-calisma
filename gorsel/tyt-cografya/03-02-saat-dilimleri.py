import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *
from matplotlib.patches import Rectangle

# Kuramsal saat dilimleri: 15° genişlikte, merkez meridyenleri 15'in katları. Ülke sınırlarına göre kırılmalar çizilmedi.
fig, ax = sekil(6.5, 4.2)
harita(ax, -180, 180, -60, 84)
for i in range(-12, 13):
    b0 = max(-180, i * 15 - 7.5); b1 = min(180, i * 15 + 7.5)
    if i % 2 == 0:
        ax.add_patch(Rectangle((b0, -60), b1 - b0, 144, fc=MAVI, alpha=0.10, ec="none", zorder=2))
for i in (-9, -6, -3, 0, 3, 6, 9):
    yazi(ax, i * 15, 76, ("+" if i > 0 else "−" if i < 0 else "") + str(abs(i)), boyut=11, renk=MAVI)
boylam(ax, 0, None, renk=MAVI)
ax.plot([180, 180], [-60, 84], color=KIRMIZI, lw=2.4, zorder=4)
ax.plot([-180, -180], [-60, 84], color=KIRMIZI, lw=2.4, zorder=4)
yazi(ax, 152, -50, "180°", boyut=11, renk=KIRMIZI)
yazi(ax, 5, -50, "0°", boyut=11, renk=MAVI)
yer(ax, 45, 39, "45° D", dx=5, dy=-4, renk=KIRMIZI)
kaydet(fig, __file__)
