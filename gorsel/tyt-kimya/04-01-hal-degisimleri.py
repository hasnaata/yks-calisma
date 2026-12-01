import sys; sys.path.insert(0, "tools")
from cizim import *

# Hâl değişimlerinin adları: üstte ısı alan (kırmızı), altta ısı veren (mavi) değişimler
fig, ax = sekil(6.2, 3.6)
ax.set_xlim(0, 12); ax.set_ylim(0, 7); ax.axis("off")
kutular = {"Katı": 1.6, "Sıvı": 6.0, "Gaz": 10.4}
for ad, x in kutular.items():
    ax.add_patch(patches.FancyBboxPatch((x - 1.15, 2.95), 2.3, 1.1, boxstyle="round,pad=0.05,rounding_size=0.25",
                                        facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4))
    ax.text(x, 3.5, ad, ha="center", va="center", fontsize=14, fontweight="bold")

def ok(x1, y1, x2, y2, renk, rad=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8, mutation_scale=16, connectionstyle=f"arc3,rad={rad}"))

# ısı alan: üst kısa oklar
ok(2.8, 3.85, 4.8, 3.85, KIRMIZI); ax.text(3.8, 4.15, "erime", ha="center", fontsize=11.5, color=KIRMIZI)
ok(7.2, 3.85, 9.2, 3.85, KIRMIZI); ax.text(8.2, 4.15, "buharlaşma", ha="center", fontsize=11.5, color=KIRMIZI)
# ısı veren: alt kısa oklar
ok(4.8, 3.15, 2.8, 3.15, MAVI); ax.text(3.8, 2.6, "donma", ha="center", fontsize=11.5, color=MAVI)
ok(9.2, 3.15, 7.2, 3.15, MAVI); ax.text(8.2, 2.6, "yoğuşma", ha="center", fontsize=11.5, color=MAVI)
# katı <-> gaz yayları
ok(1.6, 4.15, 10.4, 4.15, KIRMIZI, rad=-0.32); ax.text(6.0, 6.05, "süblimleşme", ha="center", fontsize=11.5, color=KIRMIZI)
ok(10.4, 2.85, 1.6, 2.85, MAVI, rad=-0.32); ax.text(6.0, 0.62, "kırağılaşma", ha="center", fontsize=11.5, color=MAVI)
ax.text(0.0, 6.6, "Isı alır →  tanecikler uzaklaşır", fontsize=10.5, color=KIRMIZI)
ax.text(0.0, 0.05, "Isı verir →  tanecikler yaklaşır", fontsize=10.5, color=MAVI)
kaydet(fig, __file__)
