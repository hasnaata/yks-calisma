import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'nin mutlak konumu: 36°-42° K, 26°-45° D; uç noktalar yaklaşık konumda.
fig, ax = sekil(6.5, 3.6)
turkiye(ax, kutu=(24.0, 50.0, 33.6, 43.4))
enlem(ax, 42, "42° K"); enlem(ax, 36, "36° K")
boylam(ax, 26, "26° D", renk=MAVI); boylam(ax, 45, "45° D", renk=MAVI)
yer(ax, 34.95, 42.10, "İnceburun (Sinop)", dx=6, dy=5, boyut=11)
yer(ax, 36.10, 35.82, "Beysun (Hatay)", dx=6, dy=-6, boyut=11)
yer(ax, 25.67, 40.10, "Gökçeada", dx=-4, dy=-8, boyut=11)
yer(ax, 44.80, 39.65, "Iğdır", dx=-6, dy=6, boyut=11)
ax.annotate("", xy=(45, 34.3), xytext=(26, 34.3), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.6))
ax.text(31.5, 34.45, "19° → 76 dakika", color=SARI, fontsize=11, ha="center", va="bottom", path_effects=HALE)
ax.annotate("", xy=(46.6, 42), xytext=(46.6, 36), arrowprops=dict(arrowstyle="<->", color=SARI, lw=1.6))
ax.text(46.9, 39.0, "6° ≈\n666 km", color=SARI, fontsize=11, ha="left", va="center", path_effects=HALE)
kaydet(fig, __file__)
