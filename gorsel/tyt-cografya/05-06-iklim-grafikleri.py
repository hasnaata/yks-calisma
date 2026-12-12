import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'den iki örnek iklim grafiği (tipik, yuvarlanmış değerler).
aylar = ["O", "Ş", "M", "N", "M", "H", "T", "A", "E", "E", "K", "A"]
ornekler = [
    ("Akdeniz (Antalya)", [10, 11, 13, 16, 20, 25, 28, 28, 25, 20, 15, 12],
     [230, 150, 90, 45, 30, 10, 5, 3, 12, 70, 170, 250]),
    ("Karadeniz (Rize)", [7, 7, 8, 12, 16, 20, 23, 23, 20, 16, 12, 9],
     [220, 180, 150, 95, 95, 140, 150, 190, 260, 300, 250, 240]),
]
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.4))
for ax, (ad, sic, yag) in zip(axs, ornekler):
    ax.bar(range(12), yag, color=MAVI, width=0.7, alpha=0.85)
    ax.set_ylim(0, 320); ax.set_xticks(range(12)); ax.set_xticklabels(aylar, fontsize=9)
    ax.tick_params(axis="y", labelsize=9, colors=MAVI)
    ax2 = ax.twinx(); ax2.plot(range(12), sic, color=KIRMIZI, lw=2.4, marker="o", markersize=3)
    ax2.set_ylim(-10, 40); ax2.tick_params(axis="y", labelsize=9, colors=KIRMIZI)
    ax2.set_yticks([-10, 0, 10, 20, 30, 40]); ax2.set_yticklabels(["−10", "0", "10", "20", "30", "40"])
    ax.set_title(ad, fontsize=12)
    for a in (ax, ax2): a.spines["top"].set_visible(False)
    print(ad, "yağış", sum(yag), "ort", round(sum(sic) / 12, 1), "fark", max(sic) - min(sic),
          "kış", yag[11] + yag[0] + yag[1], "ilkbahar", sum(yag[2:5]), "yaz", sum(yag[5:8]), "sonbahar", sum(yag[8:11]))
axs[0].set_ylabel("Yağış (mm)", color=MAVI, fontsize=11)
fig.text(0.995, 0.5, "Sıcaklık (°C)", rotation=90, color=KIRMIZI, fontsize=11, va="center", ha="right")
fig.tight_layout(rect=(0, 0, 0.97, 1))
kaydet(fig, __file__)
