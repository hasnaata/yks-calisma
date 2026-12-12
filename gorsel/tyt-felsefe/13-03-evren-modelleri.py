import sys; sys.path.insert(0, "tools")
from cizim import *

# Dünya merkezli (Batlamyus) ve Güneş merkezli (Kopernik) evren anlayışı, şematik
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.9))
for ax in axs:
    ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.7, 4.3); ax.set_aspect("equal"); ax.axis("off")

def yorunge(ax, r, renk=CIZGI, stil="-"):
    ax.add_patch(patches.Circle((0, 0), r, fill=False, edgecolor=renk, lw=1.3, linestyle=stil))

def cisim(ax, x, y, r, renk, ad, dx=0, dy=-0.42, boyut=10):
    ax.add_patch(patches.Circle((x, y), r, facecolor=renk, edgecolor=renk))
    ax.text(x + dx, y + dy, ad, ha="center", va="top", fontsize=boyut, color=YAZI)

# Sol: Dünya merkezli
a = axs[0]
a.add_patch(patches.Circle((0, 0), 1.1, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.3, linestyle="--"))
yorunge(a, 1.9); yorunge(a, 2.7)
cisim(a, 0, 0, 0.26, MAVI, "Dünya", dy=-0.3)
cisim(a, 0.778, 0.778, 0.11, SOLUK, "Ay", dx=0.3, dy=0.12, boyut=9)
cisim(a, -1.34, 1.34, 0.2, "#e0a100", "Güneş", dy=-0.27)
cisim(a, 1.91, -1.91, 0.12, KIRMIZI, "Mars", dy=-0.2, boyut=9)
a.text(0, 4.25, "Dünya merkezli\n(Batlamyus)", ha="center", va="top", fontsize=11, fontweight="bold", color=SARI)
a.text(0, -2.95, "sarı alan: Ay altı\ndışı: Ay üstü", ha="center", va="top", fontsize=9, color=SARI)

# Sağ: Güneş merkezli
b = axs[1]
yorunge(b, 1.2); yorunge(b, 2.0); yorunge(b, 2.7)
cisim(b, 0, 0, 0.32, "#e0a100", "Güneş", dy=-0.4)
cisim(b, 1.414, 1.414, 0.16, MAVI, "Dünya", dx=0.05, dy=-0.25)
yorunge_ay = patches.Circle((1.414, 1.414), 0.36, fill=False, edgecolor=CIZGI, lw=1)
b.add_patch(yorunge_ay)
cisim(b, 1.414 + 0.25, 1.414 + 0.26, 0.07, SOLUK, "Ay", dx=0.32, dy=0.2, boyut=9)
cisim(b, -0.85, 0.85, 0.12, SOLUK, "Venüs", dy=-0.2, boyut=9)
cisim(b, -1.91, -1.91, 0.12, KIRMIZI, "Mars", dy=-0.2, boyut=9)
b.text(0, 4.25, "Güneş merkezli\n(Kopernik)", ha="center", va="top", fontsize=11, fontweight="bold", color=MAVI)
b.text(0, -2.95, "her yerde aynı\nfiziksel özellikler", ha="center", va="top", fontsize=9, color=MAVI)
kaydet(fig, __file__)
