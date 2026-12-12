import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(6.5, 3.9)
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")

def kart(x, soru, cevap, kaynak):
    ax.add_patch(patches.FancyBboxPatch((x, 3.55), 4.5, 1.95, boxstyle="round,pad=0,rounding_size=0.15",
                                        facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4))
    ax.text(x + 0.25, 5.15, "Soru", ha="left", va="center", fontsize=9, color=MAVI, weight="bold")
    ax.text(x + 2.25, 4.3, soru, ha="center", va="center", fontsize=9.5, color=YAZI, linespacing=1.25)
    ax.annotate("", xy=(x + 2.25, 2.95), xytext=(x + 2.25, 3.5), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
    ax.add_patch(patches.FancyBboxPatch((x, 0.75), 4.5, 2.15, boxstyle="round,pad=0,rounding_size=0.15",
                                        facecolor=YESIL_ACIK, edgecolor=YESIL, lw=1.4))
    ax.text(x + 0.25, 2.55, "Hz. Peygamber'in cevabı", ha="left", va="center", fontsize=9, color=YESIL, weight="bold")
    ax.text(x + 2.25, 1.65, cevap, ha="center", va="center", fontsize=9.5, color=YAZI, linespacing=1.25)
    ax.text(x + 2.25, 0.4, kaynak, ha="center", va="center", fontsize=8.5, color=SOLUK)

kart(0.2, "Beni cennete yaklaştırıp\ncehennemden uzaklaştıracak\nbir amel söyleyin.",
     "Allah'a ibadet, O'na ortak\nkoşmamak, namaz, zekât,\nakrabaya iyilik", "Müslim, İman, 14")
kart(5.3, "İnsanları cennete en çok\ngirdiren şey nedir?",
     "Takva ve\ngüzel ahlak", "İbni Mace, Zühd, 29")
kaydet(fig, __file__)
