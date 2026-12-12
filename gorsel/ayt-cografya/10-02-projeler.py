import sys; sys.path.insert(0, "tools")
from cizim import *
from harita import *

# Bölgesel kalkınma projelerinin kapsadığı illerin merkezleri (MEBİ konu özeti haritalarına göre).
GAP = [(38.28, 37.76), (41.13, 37.88), (40.23, 37.91), (37.38, 37.06), (37.12, 36.72), (40.74, 37.31), (41.94, 37.93), (38.79, 37.16), (42.46, 37.52)]
DAP = [(43.05, 39.72), (42.70, 41.11), (40.50, 38.88), (42.11, 38.40), (39.22, 38.67), (39.49, 39.75), (41.27, 39.90), (43.74, 37.58),
       (44.04, 39.92), (43.10, 40.60), (38.31, 38.35), (41.49, 38.75), (37.02, 39.75), (39.55, 39.11), (43.38, 38.50)]
DOKAP = [(41.82, 41.18), (40.52, 41.02), (39.72, 41.00), (39.48, 40.46), (40.22, 40.26), (38.39, 40.91), (37.88, 40.98), (36.33, 41.29),
         (35.83, 40.65), (36.55, 40.31), (34.95, 40.55)]
KOP = [(32.49, 37.87), (33.22, 37.18), (34.03, 38.37), (34.68, 37.97), (34.71, 38.62), (34.17, 39.15), (33.52, 39.85), (34.81, 39.82)]

fig, ax = sekil(6.5, 3.6)
turkiye(ax, iller=True, komsular=False, kutu=(25.6, 45.0, 35.6, 42.3))
for iller, renk, sekl, ad in ((GAP, KIRMIZI, "o", "GAP"), (DAP, MAVI, "s", "DAP"), (DOKAP, YESIL, "^", "DOKAP"), (KOP, SARI, "D", "KOP")):
    x, y = zip(*iller)
    ax.plot(x, y, sekl, color=renk, markersize=8, markeredgecolor="white", markeredgewidth=0.8, zorder=5, ls="none", label=ad)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.0), fontsize=12, frameon=False, ncol=4, handletextpad=0.3, columnspacing=1.4)
kaydet(fig, __file__)
