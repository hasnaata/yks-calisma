import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 3: Akdeniz kıyısında varsayımsal K istasyonu (tipik, yuvarlanmış değerler).
aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
sic = [10, 11, 13, 16, 20, 25, 28, 28, 25, 20, 15, 12]
yag = [230, 150, 95, 50, 30, 10, 3, 3, 15, 85, 160, 260]
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.bar(range(12), yag, color=MAVI, width=0.7, alpha=0.85)
ax.set_ylim(0, 300); ax.set_xticks(range(12)); ax.set_xticklabels(aylar, fontsize=11)
ax.tick_params(axis="y", labelsize=10, colors=MAVI)
ax.set_ylabel("Yağış (mm)", color=MAVI, fontsize=11)
ax2 = ax.twinx(); ax2.plot(range(12), sic, color=KIRMIZI, lw=2.4, marker="o", markersize=4)
ax2.set_ylim(-10, 40); ax2.tick_params(axis="y", labelsize=10, colors=KIRMIZI)
ax2.set_ylabel("Sıcaklık (°C)", color=KIRMIZI, fontsize=11)
for a in (ax, ax2): a.spines["top"].set_visible(False)
print("yıllık yağış", sum(yag), "yaz (H-T-A)", sum(yag[5:8]), "en düşük", min(sic))
fig.tight_layout()
kaydet(fig, __file__)
