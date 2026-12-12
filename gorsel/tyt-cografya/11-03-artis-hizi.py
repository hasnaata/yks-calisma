import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'de yıllık nüfus artış hızı (binde), TÜİK sayım ve ADNKS verileri (yaklaşık).
# Sayım dönemleri dönem sonu yılına yazılır (1935 = 1927-1935 dönemi).
yil = [1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990, 2000,
       2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]
hiz = [21.1, 17.0, 10.6, 21.7, 27.8, 28.5, 24.6, 25.2, 25.0, 20.7, 24.9, 21.7, 18.3,
       13.1, 14.5, 15.9, 13.5, 12.0, 13.7, 13.3, 13.4, 13.5, 12.4, 14.7, 13.9, 5.5, 12.7, 7.1, 1.1]
fig, ax = sekil(6.4, 3.6)
ax.plot(yil, hiz, color=MAVI, lw=2.2, marker="o", markersize=3.5)
ax.set_xlim(1930, 2026); ax.set_ylim(0, 33)
ax.set_ylabel("Artış hızı (binde)")
ax.set_xticks([1935, 1955, 1975, 1995, 2015]); ax.set_yticks([0, 10, 20, 30])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", color=CIZGI, lw=0.6)
ax.annotate("1940-1945\n2. Dünya Savaşı yılları", (1945, 10.6), xytext=(1951, 4.5), fontsize=10, color=KIRMIZI,
            arrowprops=dict(arrowstyle="-", color=KIRMIZI, lw=0.9))
ax.annotate("1955 ve 1960\nsayımları en yüksek", (1960, 28.5), xytext=(1966, 30.5), fontsize=10, color=YESIL,
            arrowprops=dict(arrowstyle="-", color=YESIL, lw=0.9))
ax.annotate("2023", (2023, 1.1), xytext=(2009, 3.2), fontsize=10, color=SOLUK,
            arrowprops=dict(arrowstyle="-", color=SOLUK, lw=0.9))
kaydet(fig, __file__)
