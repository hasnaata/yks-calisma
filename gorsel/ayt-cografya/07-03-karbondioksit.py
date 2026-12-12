import sys; sys.path.insert(0, "tools")
from cizim import *

# Mauna Loa Gözlemevi (Hawaii), atmosferdeki CO2 yıllık ortalaması (ppm). Kaynak: NOAA GML.
yil = [1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2023]
ppm = [316.9, 320.0, 325.7, 331.1, 338.8, 346.1, 354.4, 360.8, 369.7, 380.0, 389.9, 401.0, 414.2, 421.1]
fig, ax = sekil(6.0, 3.6)
ax.plot(yil, ppm, color=KIRMIZI, lw=2.4, marker="o", markersize=4)
for y, p in ((1960, 316.9), (1990, 354.4), (2023, 421.1)):
    ax.annotate(str(round(p)), (y, p), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=11, color=YAZI)
ax.set_xlim(1956, 2027); ax.set_ylim(300, 440)
ax.set_ylabel("CO₂ (ppm)")
ax.set_xticks([1960, 1980, 2000, 2020])
ax.grid(True, axis="y", color=CIZGI, lw=0.6)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
kaydet(fig, __file__)
