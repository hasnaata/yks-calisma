import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Türkiye'de tarihî çağlarda etkinlik gösterdiğine dair bulgu bulunan volkanlar.
fig, ax = sekil(6.5, 3.4)
turkiye(ax)
def volkan(b, e, ad, dx, dy):
    ax.plot(b, e, "^", color=SARI, markersize=11, markeredgecolor="white", markeredgewidth=1, zorder=5)
    ax.annotate(ad, (b, e), xytext=(dx, dy), textcoords="offset points", ha="left" if dx > 0 else "right" if dx < 0 else "center",
                va="bottom" if dy > 0 else "top", fontsize=12, color=YAZI, path_effects=HALE, zorder=6)
volkan(44.30, 39.70, "Ağrı", 0, 8)
volkan(43.90, 39.37, "Tendürek", 0, -8)
volkan(42.23, 38.65, "Nemrut", -7, -2)
volkan(35.48, 38.53, "Erciyes", 6, 3)
volkan(34.17, 38.13, "Hasan", -6, -4)
yazi(ax, 33.0, 42.3, "Karadeniz", egik=True)
yazi(ax, 31.0, 35.3, "Akdeniz", egik=True)
kaydet(fig, __file__)
