import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *
from matplotlib.lines import Line2D

YOL_IPEK, YOL_BAHARAT, YOL_KRAL = KIRMIZI, SARI, YESIL
fig, ax = sekil(6.5, 4.6)
harita(ax, 18, 115, 5, 50)
# İpek Yolu
ok(ax, (108.9, 34.3), (66.96, 39.65), renk=YOL_IPEK, egri=0.12)
ok(ax, (66.96, 39.65), (53.0, 37.5), renk=YOL_IPEK)
ok(ax, (53.0, 37.5), (29.0, 41.0), renk=YOL_IPEK, egri=-0.2)
# Baharat Yolu
ok(ax, (75.8, 11.3), (56.0, 25.0), renk=YOL_BAHARAT, egri=-0.15)
ok(ax, (56.0, 25.0), (47.8, 30.5), renk=YOL_BAHARAT)
ok(ax, (47.8, 30.5), (36.2, 36.2), renk=YOL_BAHARAT, egri=-0.2)
ok(ax, (75.8, 11.3), (44.5, 12.0), renk=YOL_BAHARAT, egri=0.1)
ok(ax, (43.0, 13.5), (32.6, 29.8), renk=YOL_BAHARAT, egri=-0.05)
# Kral Yolu
ax.plot([28.04, 33.0, 38.0, 43.0, 48.25], [38.49, 37.9, 37.2, 35.8, 32.19], color=YOL_KRAL, lw=3, ls="--", zorder=4)
yer(ax, 108.9, 34.3, "Şian", dx=-4, dy=6)
yer(ax, 66.96, 39.65, "Semerkant", dx=0, dy=7)
yer(ax, 28.04, 38.49, "Sardes", dx=-5, dy=5)
yer(ax, 48.25, 32.19, "Susa", dx=6, dy=0)
yer(ax, 47.8, 30.5, "Basra", dx=-6, dy=-6)
yer(ax, 32.6, 29.9, "Süveyş", dx=-5, dy=-5)
yazi(ax, 78, 22, "Hindistan")
yazi(ax, 95, 40, "Çin")
yazi(ax, 29.5, 33.6, "Akdeniz", egik=True)
yazi(ax, 51.5, 42, "Hazar\nDenizi", egik=True, boyut=10)
yazi(ax, 61, 8.5, "Arap\nDenizi", egik=True, boyut=10)
el = [Line2D([0], [0], color=YOL_IPEK, lw=3, label="İpek Yolu"),
      Line2D([0], [0], color=YOL_BAHARAT, lw=3, label="Baharat Yolu"),
      Line2D([0], [0], color=YOL_KRAL, lw=3, ls="--", label="Kral Yolu")]
ax.legend(handles=el, loc="lower right", fontsize=11, framealpha=0.95)
kaydet(fig, __file__)
