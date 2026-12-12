import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 7: Türkiye'de bir istasyonun iklim grafiği (tipik, yuvarlanmış değerler).
aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
sic = [0, 1, 5, 11, 16, 20, 24, 23, 18, 12, 6, 2]
yag = [35, 30, 35, 45, 45, 25, 7, 5, 12, 30, 32, 40]
fig, ax = sekil(5.2, 3.4)
ax.bar(range(12), yag, color=MAVI, width=0.7, alpha=0.85)
ax.set_ylim(0, 100); ax.set_xticks(range(12)); ax.set_xticklabels(aylar, fontsize=10)
ax.set_ylabel("Yağış (mm)", color=MAVI, fontsize=11); ax.tick_params(axis="y", colors=MAVI, labelsize=10)
ax2 = ax.twinx(); ax2.plot(range(12), sic, color=KIRMIZI, lw=2.4, marker="o", markersize=3)
ax2.set_ylim(-10, 30); ax2.set_yticks([-10, 0, 10, 20, 30]); ax2.set_yticklabels(["−10", "0", "10", "20", "30"])
ax2.set_ylabel("Sıcaklık (°C)", color=KIRMIZI, fontsize=11); ax2.tick_params(axis="y", colors=KIRMIZI, labelsize=10)
for a in (ax, ax2): a.spines["top"].set_visible(False)
print("yağış", sum(yag), "ort", sum(sic) / 12, "fark", max(sic) - min(sic), "kış", yag[11]+yag[0]+yag[1], "ilk", sum(yag[2:5]), "yaz", sum(yag[5:8]), "son", sum(yag[8:11]))
kaydet(fig, __file__)
