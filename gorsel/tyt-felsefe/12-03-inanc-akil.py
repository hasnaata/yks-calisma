import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.5, 4.0)
ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")

ax.annotate("", xy=(9.8, 5.3), xytext=(0.2, 5.3),
            arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2, mutation_scale=18))
ax.text(0.2, 5.65, "aklın payı az", ha="left", va="bottom", fontsize=11, color=SOLUK)
ax.text(9.8, 5.65, "aklın payı çok", ha="right", va="bottom", fontsize=11, color=SOLUK)

ax.text(0.2, 4.45, "Hristiyan felsefesi", ha="left", va="center", fontsize=11, fontweight="bold", color=MAVI)
ax.text(0.2, 2.05, "İslam felsefesi", ha="left", va="center", fontsize=11, fontweight="bold", color=YESIL)

def kutu(x, y, ad, alt, renk, dolgu):
    ax.add_patch(patches.FancyBboxPatch((x - 1.4, y - 0.72), 2.8, 1.44, boxstyle="round,pad=0.05",
                                        facecolor=dolgu, edgecolor=renk, lw=1.5))
    ax.text(x, y + 0.2, ad, ha="center", va="center", fontsize=10.5, fontweight="bold", color=renk, linespacing=1.0)
    ax.text(x, y - 0.42, alt, ha="center", va="center", fontsize=10, color=YAZI)

kutu(1.55, 3.4, "Tertullian", "inanç akla karşıt", KIRMIZI, KIRMIZI_ACIK)
kutu(5.0, 3.4, "Augustinus\nAnselmus", "önce inanç", SARI, SARI_ACIK)
kutu(8.45, 3.4, "Aquinalı\nThomas", "alanlar ayrı", MAVI, MAVI_ACIK)
kutu(1.55, 1.0, "Gazâlî", "akıl sınırlı", KIRMIZI, KIRMIZI_ACIK)
kutu(5.0, 1.0, "Mâtürîdiyye", "önce vahiy", SARI, SARI_ACIK)
kutu(8.45, 1.0, "İbn Rüşd", "akıl ve din uyumlu", YESIL, YESIL_ACIK)

kaydet(fig, __file__)
