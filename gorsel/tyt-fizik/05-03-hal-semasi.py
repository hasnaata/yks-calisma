import sys; sys.path.insert(0, "tools")
from cizim import *

# Hâl değişim şeması: yukarıdan aşağı KATI, SIVI, GAZ, PLAZMA.
# Aşağı inen (sağdaki kırmızı) oklar ısı alır, yukarı çıkan (soldaki mavi) oklar ısı verir.
fig, ax = sekil(5.6, 6.4)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 11.4)
hal = [("KATI", 10.0), ("SIVI", 7.0), ("GAZ", 4.0), ("PLAZMA", 1.0)]
for ad, y in hal:
    ax.add_patch(patches.FancyBboxPatch((3.2, y - 0.55), 3.0, 1.1, boxstyle="round,pad=0.08", fc=MAVI_ACIK, ec=MAVI, lw=1.6))
    ax.text(4.7, y, ad, ha="center", va="center", fontsize=14, fontweight="bold", color=YAZI)
alan = ["Erime", "Buharlaşma", "İyonlaşma"]
veren = ["Donma", "Yoğuşma", "Deiyonizasyon"]
for i in range(3):
    y1, y2 = hal[i][1] - 0.7, hal[i + 1][1] + 0.7
    ax.annotate("", xy=(5.4, y2), xytext=(5.4, y1), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2, mutation_scale=16))
    ax.text(5.6, (y1 + y2) / 2, alan[i], color=KIRMIZI, fontsize=12, va="center")
    ax.annotate("", xy=(4.0, y1), xytext=(4.0, y2), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2, mutation_scale=16))
    ax.text(3.8, (y1 + y2) / 2, veren[i], color=MAVI, fontsize=12, va="center", ha="right")
# Süblimleşme (katı -> gaz) ve kırağılaşma (gaz -> katı): kenarlardan dolaşan oklar
ax.annotate("", xy=(6.35, 4.1), xytext=(6.35, 9.9), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8, mutation_scale=16,
            connectionstyle="arc,angleA=0,angleB=0,armA=70,armB=70,rad=12", linestyle="--"))
ax.text(9.6, 7.0, "Süblimleşme", color=KIRMIZI, fontsize=12, va="center", ha="center", rotation=90)
ax.annotate("", xy=(3.05, 9.9), xytext=(3.05, 4.1), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.8, mutation_scale=16,
            connectionstyle="arc,angleA=180,angleB=180,armA=70,armB=70,rad=12", linestyle="--"))
ax.text(-0.1, 7.0, "Kırağılaşma", color=MAVI, fontsize=12, va="center", ha="center", rotation=90)
ax.text(5.0, -0.25, "kırmızı: ısı alır     mavi: ısı verir", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
