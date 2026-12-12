import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.5, 3.0)
ax.set_xlim(0, 10); ax.set_ylim(0.2, 4.6); ax.axis("off")

# Ölçek oku
ax.annotate("", xy=(9.8, 3.6), xytext=(0.2, 3.6),
            arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2, mutation_scale=18))
ax.text(0.2, 4.05, "özgürlük yok", ha="left", va="bottom", fontsize=11, color=SOLUK)
ax.text(9.8, 4.05, "mutlak özgürlük", ha="right", va="bottom", fontsize=11, color=SOLUK)

def kutu(x, baslik, alt, renk, dolgu):
    ax.plot([x], [3.6], "o", color=renk, markersize=11, zorder=3)
    ax.add_patch(patches.FancyBboxPatch((x - 1.5, 0.35), 3.0, 2.45, boxstyle="round,pad=0.05",
                                        facecolor=dolgu, edgecolor=renk, lw=1.6))
    ax.plot([x, x], [2.85, 3.45], color=renk, lw=1.6)
    ax.text(x, 2.25, baslik, ha="center", va="center", fontsize=10.5, fontweight="bold", color=renk)
    ax.text(x, 1.05, alt, ha="center", va="center", fontsize=10, color=YAZI)

kutu(1.65, "Determinizm\nFatalizm", "özgür değil\nsorumlu değil", KIRMIZI, KIRMIZI_ACIK)
kutu(5.0, "Otodeterminizm", "kişiliği ölçüsünde\nözgür ve sorumlu", SARI, SARI_ACIK)
kutu(8.35, "İndeterminizm", "tamamen özgür\ntamamen sorumlu", YESIL, YESIL_ACIK)

kaydet(fig, __file__)
