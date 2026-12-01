import sys; sys.path.insert(0, "tools")
from cizim import *

# Mol köprüsü: kütle, tanecik sayısı ve gaz hacmi mol üzerinden birbirine çevrilir
fig, ax = sekil(6.2, 5.0)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 8)

def kutu(x, y, w, h, metin, kenar, dolgu, boyut=13, kalin=False):
    ax.add_patch(patches.FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.12",
                                        fc=dolgu, ec=kenar, lw=1.8))
    ax.text(x, y, metin, ha="center", va="center", fontsize=boyut, color=YAZI,
            fontweight="bold" if kalin else "normal")

kutu(5, 4.6, 2.4, 1.2, "Mol sayısı\n$n$", MAVI, MAVI_ACIK, 14, True)
kutu(1.55, 7.0, 2.7, 1.1, "Kütle\n$m$ (g)", YESIL, YESIL_ACIK)
kutu(8.45, 7.0, 2.7, 1.1, "Tanecik sayısı\n$N$", SARI, SARI_ACIK)
kutu(5, 1.0, 3.6, 1.1, "Gaz hacmi\n$V$ (L)", KIRMIZI, KIRMIZI_ACIK)

ok = dict(arrowstyle="-|>", lw=1.6, mutation_scale=16)
# kütle <-> mol
ax.annotate("", xy=(3.75, 4.95), xytext=(1.9, 6.35), arrowprops=dict(color=YESIL, **ok))
ax.annotate("", xy=(1.25, 6.35), xytext=(3.75, 4.3), arrowprops=dict(color=YESIL, **ok))
ax.text(3.15, 5.95, "$\\div\\ M_A$", color=YESIL, fontsize=13)
ax.text(0.55, 4.9, "$\\times\\ M_A$", color=YESIL, fontsize=13)
# tanecik <-> mol
ax.annotate("", xy=(6.25, 4.95), xytext=(8.1, 6.35), arrowprops=dict(color=SARI, **ok))
ax.annotate("", xy=(8.75, 6.35), xytext=(6.25, 4.3), arrowprops=dict(color=SARI, **ok))
ax.text(5.95, 5.95, "$\\div\\ N_A$", color=SARI, fontsize=13)
ax.text(8.0, 4.9, "$\\times\\ N_A$", color=SARI, fontsize=13)
# hacim <-> mol
ax.annotate("", xy=(4.6, 3.9), xytext=(4.6, 1.65), arrowprops=dict(color=KIRMIZI, **ok))
ax.annotate("", xy=(5.4, 1.65), xytext=(5.4, 3.9), arrowprops=dict(color=KIRMIZI, **ok))
ax.text(4.45, 2.75, "$\\div\\ 22{,}4$", color=KIRMIZI, fontsize=12, ha="right")
ax.text(5.55, 2.75, "$\\times\\ 22{,}4$", color=KIRMIZI, fontsize=12, ha="left")
ax.text(5, 0.05, "22,4 L/mol: normal koşul (0 °C, 1 atm), yalnızca gaz", ha="center", fontsize=10.5, color=SOLUK)
kaydet(fig, __file__)
