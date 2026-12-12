import sys; sys.path.insert(0, "tools")
from cizim import *

# Orta Asya kültür merkezleri zaman çizelgesi (ölçekli: yatay eksen MÖ yıllar)
kulturler = [("Anav", 4000, 1000, MAVI, MAVI_ACIK),
             ("Afanesyevo", 2500, 1700, YESIL, YESIL_ACIK),
             ("Andronova", 1700, 1200, YESIL, YESIL_ACIK),
             ("Karasuk", 1200, 700, SARI, SARI_ACIK),
             ("Tagar", 700, 300, KIRMIZI, KIRMIZI_ACIK)]
fig, ax = sekil(6.4, 3.4)
ax.set_xlim(-4150, -150); ax.set_ylim(-0.9, len(kulturler) - 0.2); ax.axis("off")
for i, (ad, bas, son, renk, dolgu) in enumerate(kulturler):
    y = len(kulturler) - 1 - i
    ax.add_patch(patches.FancyBboxPatch((-bas, y - 0.32), bas - son, 0.64, boxstyle="round,pad=0,rounding_size=40",
                                        facecolor=dolgu, edgecolor=renk, lw=1.4, mutation_aspect=0.004))
    if ad == "Anav":
        ax.text(-bas + 80, y, ad, ha="left", va="center", fontsize=12, color=renk, fontweight="bold")
    elif ad == "Tagar":
        ax.text(-bas - 60, y, ad, ha="right", va="center", fontsize=12, color=renk, fontweight="bold")
    else:
        ax.text(-bas - 60, y, ad, ha="right", va="center", fontsize=12, color=renk, fontweight="bold")
# eksen
ax.annotate("", xy=(-200, -0.55), xytext=(-4100, -0.55), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
for t in (4000, 3000, 2000, 1000):
    ax.plot([-t, -t], [-0.62, -0.48], color=SOLUK, lw=1.2)
    ax.text(-t, -0.72, f"MÖ {t}", ha="center", va="top", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
