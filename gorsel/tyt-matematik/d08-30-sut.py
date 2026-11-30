import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, soru 30: bir çiftlikteki 40 ineğin günlük süt miktarı histogramı.
SINIF = ["10–14", "15–19", "20–24", "25–29", "30–34"]
SAYI = [4, 10, 14, 8, 4]
fig, ax = sekil(6, 4.4)
for i, s in enumerate(SAYI):
    ax.bar(i, s, width=1.0, color=MAVI_ACIK, edgecolor=MAVI, lw=1.4, zorder=3)
    ax.hlines(s, -0.7, i - 0.5, color=SOLUK, lw=0.8, ls=":", zorder=1)
ax.set_xticks(range(len(SINIF))); ax.set_xticklabels(SINIF)
ax.set_yticks([0, 2, 4, 6, 8, 10, 12, 14, 16])
ax.set_xlim(-0.7, len(SINIF) - 0.4); ax.set_ylim(0, 16.5)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Günlük süt miktarı (litre)")
ax.set_ylabel("İnek sayısı")
kaydet(fig, __file__)
