import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *
from matplotlib.lines import Line2D

fig, ax = sekil(6.5, 4.2)
harita(ax, -130, 100, -60, 60)
# Ümit Burnu yolu
ok(ax, (-9.1, 38.7), (-22, 5), renk=MAVI, egri=0.15)
ok(ax, (-22, 5), (18.5, -36), renk=MAVI, egri=0.2)
ok(ax, (18.5, -36), (40, -4), renk=MAVI, egri=0.2)
ok(ax, (40, -4), (75.8, 11.3), renk=MAVI, egri=0.1)
# Akdeniz–Kızıldeniz kısa yolu (Süveyş)
ax.plot([-9.1, -5.6, 10, 20, 32.4, 43.4, 52, 75.8], [38.7, 36.0, 37.6, 34.2, 31.0, 12.6, 13.5, 11.3], color=KIRMIZI, lw=2.2, ls="--", zorder=4)
yer(ax, -9.1, 38.7, "Lizbon", dx=-5, dy=4, boyut=11)
yer(ax, 18.5, -34.4, "Ümit Burnu", dx=6, dy=-6, boyut=11)
yer(ax, 75.8, 11.3, "Hindistan", dx=4, dy=5, boyut=11)
yer(ax, 32.4, 30.6, "Süveyş", dx=0, dy=8, boyut=11)
yer(ax, -79.7, 9.1, "Panama\nKanalı", dx=-6, dy=-3, renk=KIRMIZI, boyut=11)
yer(ax, -70.9, -53.5, "Macellan\nBoğazı", dx=6, dy=4, renk=KIRMIZI, boyut=11)
yazi(ax, -35, 25, "Atlas\nOkyanusu", egik=True, boyut=10)
yazi(ax, -115, -15, "Büyük\nOkyanus", egik=True, boyut=10)
yazi(ax, 72, -8, "Hint\nOkyanusu", egik=True, boyut=10)
el = [Line2D([0], [0], color=MAVI, lw=2.5, label="Keşiflerle açılan yol"),
      Line2D([0], [0], color=KIRMIZI, lw=2.5, ls="--", label="Süveyş açıldıktan sonra")]
ax.legend(handles=el, loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2, fontsize=10, frameon=False)
kaydet(fig, __file__)
