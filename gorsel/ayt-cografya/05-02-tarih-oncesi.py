import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 3.4)
harita(ax, 25.8, 45, 35.6, 42.6)
for b, e, ad, dx, dy in ((28.70, 41.05, "Yarımburgaz", 5, 4), (36.45, 41.22, "Tekkeköy", 5, 4),
                         (30.57, 36.95, "Karain, Beldibi,\nBelbaşı", -6, -2)):
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=SARI)
for b, e, ad, dx, dy in ((32.83, 37.67, "Çatalhöyük", 5, 4), (30.08, 37.58, "Hacılar", -5, 4),
                         (39.73, 38.22, "Çayönü", 5, 4), (38.92, 37.22, "Göbeklitepe", -5, -4)):
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=MAVI)
yazi(ax, 34.5, 42.1, "Karadeniz", egik=True)
yazi(ax, 33.0, 35.85, "Akdeniz", egik=True)
ax.text(0.99, 0.80, "● Paleolitik Çağ", color=SARI, fontsize=11, ha="right", va="bottom", transform=ax.transAxes, path_effects=HALE)
ax.text(0.99, 0.88, "● Neolitik Çağ", color=MAVI, fontsize=11, ha="right", va="bottom", transform=ax.transAxes, path_effects=HALE)
kaydet(fig, __file__)
