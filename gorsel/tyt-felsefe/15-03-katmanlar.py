import sys; sys.path.insert(0, "tools")
from cizim import *

# Hartmann: gerçek (reel) varlığın dört katmanı ve her katmanı inceleyen alan (alttan üste)
katmanlar = [("İnorganik katman", "cansız varlıklar", "Fizik", MAVI, MAVI_ACIK),
             ("Organik katman", "bitki, tek hücreli canlı", "Biyoloji", YESIL, YESIL_ACIK),
             ("Ruhsal katman", "insan ve hayvan davranışı", "Psikoloji", SARI, SARI_ACIK),
             ("Tinsel katman", "düşünce, sanat, kültür, dil", "Felsefe", KIRMIZI, KIRMIZI_ACIK)]
fig, ax = sekil(6.5, 4.2)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, 4.6); ax.axis("off")
for i, (ad, icerik, alan, renk, dolgu) in enumerate(katmanlar):
    y = i * 1.0
    ax.add_patch(patches.FancyBboxPatch((0.1, y + 0.08), 6.6, 0.84, boxstyle="round,pad=0.02",
                                        facecolor=dolgu, edgecolor=renk, lw=1.5))
    ax.text(0.4, y + 0.62, ad, ha="left", va="center", fontsize=12.5, fontweight="bold", color=renk)
    ax.text(0.4, y + 0.3, icerik, ha="left", va="center", fontsize=10.5, color=YAZI)
    ax.annotate("", xy=(7.5, y + 0.5), xytext=(6.8, y + 0.5), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.2))
    ax.text(7.65, y + 0.5, alan, ha="left", va="center", fontsize=12, color=renk, fontweight="bold")
ax.text(3.4, 4.3, "Gerçek (reel) varlık", ha="center", va="center", fontsize=12, color=SOLUK)
ax.text(8.4, 4.3, "İnceleyen alan", ha="center", va="center", fontsize=12, color=SOLUK)
ax.text(3.4, -0.3, "alttaki katman üsttekinin dayanağıdır", ha="center", va="center", fontsize=10, color=SOLUK, style="italic")
kaydet(fig, __file__)
