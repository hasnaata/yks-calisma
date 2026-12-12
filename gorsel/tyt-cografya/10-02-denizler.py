import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'yi çevreleyen denizler ve ortalama tuzlulukları (MEBİ konu özeti).
fig, ax = sekil(6.5, 3.6)
turkiye(ax, kutu=(24.5, 45.0, 34.3, 43.6))
yazi(ax, 36.0, 42.9, "Karadeniz  ‰18", egik=True)
yazi(ax, 32.0, 35.2, "Akdeniz  ‰38", egik=True)
yazi(ax, 25.6, 37.7, "Ege\nDenizi\n‰35", egik=True, boyut=11)
t = ax.annotate("Marmara Denizi ‰22", xy=(28.0, 40.75), xytext=(27.2, 42.25), ha="center", va="center", color=MAVI,
                fontsize=11, style="italic", path_effects=HALE, zorder=6,
                arrowprops=dict(arrowstyle="-", color=MAVI, lw=1, shrinkA=2, shrinkB=0))
kaydet(fig, __file__)
