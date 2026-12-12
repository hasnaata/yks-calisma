import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Seçilmiş ulaşım hatları (şematik: şehirler arası düz çizgiler, gerçek güzergâh değil).
fig, ax = sekil(6.5, 3.7)
turkiye(ax)
yht = [[(29.0, 41.0), (29.92, 40.77), (29.98, 40.14), (30.52, 39.78), (32.85, 39.93)],
       [(32.85, 39.93), (32.49, 37.87), (33.22, 37.18)],
       [(32.85, 39.93), (33.52, 39.85), (34.81, 39.82), (37.02, 39.75)]]
for i, h in enumerate(yht):
    x, y = zip(*h); ax.plot(x, y, color=KIRMIZI, lw=2.6, zorder=4, label="Yüksek hızlı tren" if i == 0 else None)
x, y = zip(*[(43.10, 40.60), (43.35, 41.20), (44.80, 41.72)])
ax.plot(x, y, color=MAVI, lw=2.6, ls=(0, (4, 2)), zorder=4, label="Kars–Tiflis–Bakü demir yolu")
x, y = zip(*[(41.13, 37.88), (36.22, 36.84)])
ax.plot(x, y, color=YESIL, lw=2.6, ls=(0, (1, 1.5)), zorder=4, label="Batman–Dörtyol boru hattı")
yer(ax, 29.0, 41.0, "İstanbul", dx=-4, dy=5)
yer(ax, 30.52, 39.78, "Eskişehir", dx=-4, dy=-5)
yer(ax, 32.85, 39.93, "Ankara", dx=0, dy=6)
yer(ax, 32.49, 37.87, "Konya", dx=-5, dy=-3)
yer(ax, 33.22, 37.18, "Karaman", dx=-6, dy=-5)
yer(ax, 37.02, 39.75, "Sivas", dx=0, dy=6)
yer(ax, 43.10, 40.60, "Kars", dx=-5, dy=-5)
yer(ax, 44.80, 41.72, "Tiflis", dx=-5, dy=5)
yer(ax, 41.13, 37.88, "Batman", dx=5, dy=4)
yer(ax, 36.22, 36.84, "Dörtyol", dx=6, dy=-6)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.02), fontsize=11, frameon=False, ncol=2, handlelength=2.2, columnspacing=1.2)
kaydet(fig, __file__)
