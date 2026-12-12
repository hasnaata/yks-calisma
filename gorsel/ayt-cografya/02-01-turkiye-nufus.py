import sys; sys.path.insert(0, "tools")
from cizim import *

# Nüfus sayımları (1927-2000) ve adrese dayalı kayıt sistemi (2010, 2020), milyon kişi, TÜİK
yil = [1927, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990, 2000, 2010, 2020]
nufus = [13.65, 16.16, 17.82, 18.79, 20.95, 24.06, 27.75, 31.39, 35.61, 40.35, 44.74, 50.66, 56.47, 67.80, 73.72, 83.61]
fig, ax = sekil(6.4, 3.8)
donemler = [(1923, 1965, YESIL_ACIK, "Artırma"), (1965, 1980, KIRMIZI_ACIK, "Azaltma"),
            (1980, 2005, SARI_ACIK, "Azaltma\nve nitelik"), (2005, 2024, MAVI_ACIK, "Artırma")]
for a, b, renk, ad in donemler:
    ax.axvspan(a, b, color=renk, zorder=0)
    ax.text((a + b) / 2, 3, ad, ha="center", va="bottom", fontsize=10.5, color=YAZI)
ax.plot(yil, nufus, color=MAVI, marker="o", markersize=4, zorder=3)
for y, n, dx, dy, ha in ((1927, 13.65, 4, 8, "left"), (1965, 31.39, -4, 7, "right"), (1980, 44.74, -4, 7, "right"), (2020, 83.61, -4, 7, "right")):
    ax.annotate(f"{n:.1f}".replace(".", ","), (y, n), xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=11, color=MAVI)
ax.set_xlim(1923, 2024); ax.set_ylim(0, 90)
ax.set_xticks([1923, 1965, 1980, 2005]); ax.set_ylabel("Nüfus (milyon)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
