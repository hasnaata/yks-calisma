import sys; sys.path.insert(0, "tools")
from cizim import *

# Kuzey Yarım Küre, yaklaşık 12° enlemindeki bir yerin aylık sıcaklık ve yağışı (deneme 1, soru 1)
aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
sicaklik = [25, 27, 30, 31, 30, 28, 26, 25, 26, 27, 26, 25]
yagis = [0, 1, 5, 20, 70, 140, 210, 250, 160, 40, 3, 0]

fig, ax = sekil(6, 3.8)
x = np.arange(12)
ax.bar(x, yagis, color=MAVI_ACIK, edgecolor=MAVI, linewidth=1, width=0.7)
ax.set_ylim(0, 300); ax.set_ylabel("Yağış (mm)", color=MAVI)
ax.set_xticks(x); ax.set_xticklabels(aylar)
ax.set_xlabel("Aylar")
for s in ("top",): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax2 = ax.twinx()
ax2.plot(x, sicaklik, color=KIRMIZI, marker="o", markersize=5)
ax2.set_ylim(0, 40); ax2.set_ylabel("Sıcaklık (°C)", color=KIRMIZI)
ax2.spines["top"].set_visible(False)
kaydet(fig, __file__)
