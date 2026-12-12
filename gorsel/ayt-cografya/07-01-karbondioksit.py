import sys; sys.path.insert(0, "tools")
from cizim import *

# Mauna Loa Gözlemevi (Hawaii) yıllık ortalama CO2 derişimi, ppm (NOAA).
yil = [1960, 1970, 1980, 1990, 2000, 2010, 2020, 2023]
co2 = [316.9, 325.7, 338.8, 354.4, 369.7, 389.9, 414.2, 421.1]
fig, ax = sekil(6.2, 3.6)
ax.plot(yil, co2, color=KIRMIZI, marker="o", markersize=5)
for x, y in zip(yil, co2):
    if x in (1960, 1990, 2023):
        ax.text(x, y + 6, f"{y:.0f}", ha="center", fontsize=11, color=KIRMIZI)
ax.set_xlim(1955, 2028); ax.set_ylim(300, 440)
ax.set_ylabel("CO₂ (milyonda pay)")
ax.set_xticks([1960, 1980, 2000, 2020])
ax.grid(axis="y", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
kaydet(fig, __file__)
