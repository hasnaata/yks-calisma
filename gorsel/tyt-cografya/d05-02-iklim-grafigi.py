import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 2: bir istasyonun iklim grafiği (tipik, yuvarlanmış değerler).
aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
sic = [23, 22, 20, 17, 14, 11, 11, 12, 14, 17, 20, 22]
yag = [2, 3, 8, 30, 110, 160, 150, 110, 50, 20, 8, 4]
fig, ax = sekil(5.2, 3.4)
ax.bar(range(12), yag, color=MAVI, width=0.7, alpha=0.85)
ax.set_ylim(0, 200); ax.set_xticks(range(12)); ax.set_xticklabels(aylar, fontsize=10)
ax.set_ylabel("Yağış (mm)", color=MAVI, fontsize=11); ax.tick_params(axis="y", colors=MAVI, labelsize=10)
ax2 = ax.twinx(); ax2.plot(range(12), sic, color=KIRMIZI, lw=2.4, marker="o", markersize=3)
ax2.set_ylim(0, 40); ax2.set_yticks([0, 10, 20, 30, 40])
ax2.set_ylabel("Sıcaklık (°C)", color=KIRMIZI, fontsize=11); ax2.tick_params(axis="y", colors=KIRMIZI, labelsize=10)
for a in (ax, ax2): a.spines["top"].set_visible(False)
print("yağış", sum(yag), "ort", sum(sic) / 12, "fark", max(sic) - min(sic))
kaydet(fig, __file__)
