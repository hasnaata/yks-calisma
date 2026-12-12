import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Kuzey Atlantik: sıcak Golf Stream (Golfstrim) ve Kuzey Atlantik akıntısı Avrupa'nın batı kıyısını ılıtır;
# soğuk Labrador akıntısı Kuzey Amerika'nın doğu kıyısını soğutur. Bergen ile Labrador kıyısı yaklaşık aynı enlemdedir.
fig, ax = sekil(6.5, 4.2)
harita(ax, -85, 25, 25, 72)
ok(ax, (-80, 27), (-55, 40), renk=KIRMIZI, egri=-0.15)
ok(ax, (-50, 44), (-15, 55), renk=KIRMIZI, egri=-0.1)
ok(ax, (-12, 58), (5, 66), renk=KIRMIZI, egri=-0.1)
ok(ax, (-60, 66), (-54, 52), renk=MAVI, egri=0.15)
ok(ax, (-53, 49), (-64, 42), renk=MAVI, egri=0.1)
yer(ax, 5.3, 60.4, "Bergen", dx=6, dy=-6)
yazi(ax, -61, 58, "Labrador", boyut=11)
enlem(ax, 60, "60° K", renk=SOLUK)
yazi(ax, -45, 31, "Atlas Okyanusu", egik=True, boyut=12)
_ = ax.text(-82, 69.5, "Sıcak akıntı", color=KIRMIZI, fontsize=11, weight="bold", path_effects=HALE, zorder=7)
_ = ax.text(-82, 66.5, "Soğuk akıntı", color=MAVI, fontsize=11, weight="bold", path_effects=HALE, zorder=7)
kaydet(fig, __file__)
