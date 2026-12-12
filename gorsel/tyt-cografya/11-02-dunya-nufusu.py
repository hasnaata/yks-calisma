import sys; sys.path.insert(0, "tools")
from cizim import *

# Dünya nüfusunun milyarlık eşikleri aştığı yıllar (BM tahminleri, yaklaşık).
yil = [1804, 1927, 1960, 1974, 1987, 1999, 2011, 2022]
nuf = [1, 2, 3, 4, 5, 6, 7, 8]
fig, ax = sekil(6.4, 3.4)
ax.plot(yil, nuf, color=MAVI, marker="o", markersize=6)
for x, y in zip(yil, nuf):
    ax.text(x - 4, y + 0.25, str(x), ha="right", va="bottom", fontsize=10, color=SOLUK)
ax.set_xlim(1780, 2040); ax.set_ylim(0, 9.2)
ax.set_yticks(range(0, 10, 2)); ax.set_yticklabels([f"{i} milyar" if i else "0" for i in range(0, 10, 2)])
ax.set_xticks([1800, 1850, 1900, 1950, 2000])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, lw=0.6)
ax.text(1860, 4.5, "1 milyardan 2 milyara:\nyaklaşık 120 yıl", fontsize=11, color=SARI, ha="center")
ax.text(2038, 0.6, "Son milyarlar:\nyaklaşık 12 yıl", fontsize=11, color=KIRMIZI, ha="right")
kaydet(fig, __file__)
