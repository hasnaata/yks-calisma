import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, soru 6: bir vadi kasabasında havadaki kükürt dioksit miktarı (varsayımsal veri)
yil = [2000, 2002, 2004, 2006, 2008, 2010, 2012, 2014, 2016, 2018, 2020, 2022]
so2 = [14, 15, 14, 16, 58, 84, 92, 95, 41, 22, 18, 17]

fig, ax = sekil(6, 3.8)
ax.axvspan(2007, 2015.5, color=SARI_ACIK, zorder=0)
ax.plot(yil, so2, color=KIRMIZI, marker="o", markersize=5)
ax.annotate("2007: kömürle çalışan\ntermik santral açıldı", xy=(2007, 36), xytext=(2000.3, 62),
            fontsize=10, color=YAZI, arrowprops=dict(arrowstyle="->", color=SOLUK))
ax.annotate("2015: bacalara\nfiltre takıldı", xy=(2015.5, 60), xytext=(2017.2, 70),
            fontsize=10, color=YAZI, arrowprops=dict(arrowstyle="->", color=SOLUK))
ax.set_xlim(1999, 2023); ax.set_ylim(0, 110)
ax.set_xticks([2000, 2005, 2010, 2015, 2020], ["2000", "2005", "2010", "2015", "2020"])
ax.set_yticks([0, 25, 50, 75, 100])
ax.set_ylabel("Kükürt dioksit (µg/m³)", fontsize=11)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout()
kaydet(fig, __file__)
