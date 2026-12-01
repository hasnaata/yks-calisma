import sys; sys.path.insert(0, "tools")
from cizim import *

# Kütlesi 60 kg olan astronot: Dünya'da g = 10 N/kg, Ay'da g = 1,6 N/kg.
m, gD, gA = 60, 10, 1.6
GD, GA = m * gD, m * gA          # 600 N, 96 N
fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.8, 3.4))
for ax, degerler, birim, baslik, renk, ust in [(a1, (m, m), "kg", "Kütle", MAVI, 75), (a2, (GD, GA), "N", "Ağırlık", KIRMIZI, 750)]:
    ax.bar([0, 1], degerler, width=0.55, color=[renk, renk], alpha=0.9)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["Dünya", "Ay"])
    ax.set_ylim(0, ust); ax.set_yticks([])
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    for i, d in enumerate(degerler):
        ax.text(i, d + ust * 0.03, f"{d:g} {birim}".replace(".", ","), ha="center", va="bottom", fontsize=13, color=YAZI)
    ax.set_title(baslik, fontsize=14, color=renk, pad=6)
fig.tight_layout(w_pad=2.5)
kaydet(fig, __file__)
