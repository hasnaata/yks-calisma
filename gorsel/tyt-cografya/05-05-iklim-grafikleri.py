import sys; sys.path.insert(0, "tools")
from cizim import *

# Örnek iklim grafikleri (tipik, yuvarlanmış değerler): sütun yağış, çizgi sıcaklık.
aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
ornekler = [
    ("Ekvatoral iklim", [26, 26, 26.5, 26.5, 26, 25, 24, 24.5, 25.5, 26, 26.5, 26],
     [230, 200, 220, 200, 160, 130, 110, 120, 140, 170, 190, 220]),
    ("Akdeniz iklimi", [10, 11, 13, 16, 20, 25, 28, 28, 25, 20, 15, 11],
     [210, 150, 95, 50, 30, 8, 3, 3, 15, 75, 150, 210]),
]
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.4))
for ax, (ad, sic, yag) in zip(axs, ornekler):
    ax.bar(range(12), yag, color=MAVI, width=0.7, alpha=0.85)
    ax.set_ylim(0, 300); ax.set_xticks(range(12)); ax.set_xticklabels(aylar, fontsize=9)
    ax.tick_params(axis="y", labelsize=9, colors=MAVI)
    ax2 = ax.twinx(); ax2.plot(range(12), sic, color=KIRMIZI, lw=2.4, marker="o", markersize=3)
    ax2.set_ylim(-10, 40); ax2.tick_params(axis="y", labelsize=9, colors=KIRMIZI)
    ax.set_title(ad, fontsize=12)
    for a in (ax, ax2): a.spines["top"].set_visible(False)
    print(ad, "yıllık yağış", sum(yag), "ort", round(sum(sic) / 12, 1), "fark", max(sic) - min(sic))
axs[0].set_ylabel("Yağış (mm)", color=MAVI, fontsize=11)
fig.text(0.995, 0.5, "Sıcaklık (°C)", rotation=90, color=KIRMIZI, fontsize=11, va="center", ha="right")
fig.tight_layout(rect=(0, 0, 0.97, 1))
kaydet(fig, __file__)
