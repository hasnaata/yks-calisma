import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye: 2. dilim (22,5°-37,5° D, merkez 30° D) ve 3. dilim (37,5°-52,5° D, merkez 45° D).
fig, ax = sekil(6.5, 3.6)
turkiye(ax, kutu=(25.0, 46.0, 34.3, 43.2))
alan(ax, [(25.0, 34.3), (37.5, 34.3), (37.5, 43.2), (25.0, 43.2)], renk=MAVI, alfa=0.08)
alan(ax, [(37.5, 34.3), (46.0, 34.3), (46.0, 43.2), (37.5, 43.2)], renk=YESIL, alfa=0.08)
boylam(ax, 30, "30° D", renk=MAVI)
boylam(ax, 45, None, renk=YESIL)
ax.text(44.9, 43.0, "45° D", color=YESIL, fontsize=11, ha="right", va="top", path_effects=HALE, zorder=6)
ax.plot([37.5, 37.5], [34.3, 43.2], color=SOLUK, lw=1.2, zorder=4)
yazi(ax, 31.0, 35.2, "2. saat dilimi", boyut=11, renk=MAVI)
yazi(ax, 41.8, 35.2, "3. saat dilimi", boyut=11, renk=YESIL)
ax.text(37.7, 43.0, "37,5° D", color=SOLUK, fontsize=11, ha="left", va="top", path_effects=HALE, zorder=6)
kaydet(fig, __file__)
