import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç ölçek, Celsius değerine göre aynı yükseklikte (ölçekli): kaynama, donma, mutlak sıfır.
fig, ax = sekil(6.2, 5.2)
ax.axis("off")
olcek = [("Celsius", "°C", 1.6, ["100", "0", "−273"], "100 bölme"),
         ("Fahrenheit", "°F", 3.6, ["212", "32", "−459"], "180 bölme"),
         ("Kelvin", "K", 5.6, ["373", "273", "0"], "100 bölme")]
seviye = [100, 0, -273]
ad = ["Suyun kaynama\nsıcaklığı", "Suyun donma\nsıcaklığı", "Mutlak sıfır"]
for y, a in zip(seviye, ad):
    ax.plot([0.9, 6.5], [y, y], color=CIZGI, lw=1, ls="--", zorder=1)
    ax.text(0.75, y, a, ha="right", va="center", fontsize=10.5, color=SOLUK)
for isim, birim, x, degerler, bolme in olcek:
    ax.add_patch(patches.FancyBboxPatch((x - 0.14, -285), 0.28, 395, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor="white", edgecolor=SOLUK, lw=1.5, zorder=2, mutation_aspect=40))
    ax.add_patch(patches.Rectangle((x - 0.05, -280), 0.1, 300, color=KIRMIZI, zorder=3))
    for y, d in zip(seviye, degerler):
        ax.plot([x - 0.22, x + 0.22], [y, y], color=YAZI, lw=1.6, zorder=4)
        ax.text(x + 0.3, y, f"{d} {birim}", va="center", fontsize=11.5, zorder=5,
                bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.annotate("", xy=(x - 0.32, 100), xytext=(x - 0.32, 0), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.3))
    ax.text(x - 0.4, 50, bolme, rotation=90, ha="right", va="center", fontsize=10, color=MAVI)
    ax.text(x, 125, isim, ha="center", va="bottom", fontsize=12.5, fontweight="bold")
ax.set_xlim(-1.1, 6.6); ax.set_ylim(-300, 150)
kaydet(fig, __file__)
