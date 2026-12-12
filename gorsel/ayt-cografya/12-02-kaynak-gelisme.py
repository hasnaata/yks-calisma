import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

fig, ax = sekil(6.5, 4.3)
harita(ax, -170, 180, -58, 78)
# Kaynakları zengin ve gelişmiş
for b, e, ad, dx, dy in [(10.75, 59.9, "Norveç", -6, 4), (-100, 58, "Kanada", 6, 4), (-98, 39, "ABD", 6, -4)]:
    yer(ax, b, e, ad, dx=dx, dy=dy, renk=YESIL, boyut=11)
# Kaynakları sınırlı ama gelişmiş
yer(ax, 139.7, 35.7, "Japonya", dx=-6, dy=-6, renk=MAVI, boyut=11)
# Kaynakları zengin ama kalkınamamış
yer(ax, -66.9, 8.0, "Venezuela", dx=6, dy=-4, renk=KIRMIZI, boyut=11)
# Tarıma dayalı, sanayisi zayıf
yer(ax, 38.7, 9.0, "Etiyopya", dx=6, dy=-4, renk=SARI, boyut=11)
from matplotlib.lines import Line2D
el = [Line2D([], [], marker="o", ls="", color=c, markersize=7, label=t) for c, t in
      [(YESIL, "Kaynak zengin, gelişmiş"), (MAVI, "Kaynak sınırlı, gelişmiş"),
       (KIRMIZI, "Kaynak zengin, kalkınamamış"), (SARI, "Tarıma dayalı, sanayisi zayıf")]]
ax.legend(handles=el, loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2, fontsize=11, frameon=False, handletextpad=0.2, columnspacing=1.0)
kaydet(fig, __file__)
