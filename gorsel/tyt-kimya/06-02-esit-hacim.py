import sys; sys.path.insert(0, "tools")
from cizim import *

# Normal koşulda 22,4 L'lik üç eş kap: her birinde 1 mol gaz (eşit tanecik), kütleler farklı
fig, ax = sekil(6.3, 3.6)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 13.2); ax.set_ylim(-1.6, 5.4)
yer = [(0.8, 0.6), (2.4, 1.4), (1.3, 2.5), (3.0, 3.1), (0.9, 3.9), (2.6, 0.5)]
gazlar = [("He", 1, MAVI, MAVI_ACIK, "4 g"), ("O$_2$", 2, KIRMIZI, KIRMIZI_ACIK, "32 g"), ("CO$_2$", 3, YESIL, YESIL_ACIK, "44 g")]
for i, (ad, n, kenar, dolgu, kutle) in enumerate(gazlar):
    x0 = 0.2 + i * 4.5
    ax.add_patch(patches.Rectangle((x0, 0), 3.8, 4.6, fc="none", ec=SOLUK, lw=1.6))
    for (px, py) in yer:
        if n == 1:
            ax.add_patch(patches.Circle((x0 + px, py), 0.26, fc=dolgu, ec=kenar, lw=1.3))
        elif n == 2:
            for d in (-0.2, 0.2):
                ax.add_patch(patches.Circle((x0 + px + d, py), 0.22, fc=dolgu, ec=kenar, lw=1.2))
        else:
            ax.add_patch(patches.Circle((x0 + px - 0.36, py), 0.19, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.1))
            ax.add_patch(patches.Circle((x0 + px + 0.36, py), 0.19, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.1))
            ax.add_patch(patches.Circle((x0 + px, py), 0.2, fc=dolgu, ec=kenar, lw=1.2, zorder=3))
    ax.text(x0 + 1.9, 5.0, ad, ha="center", fontsize=14, fontweight="bold", color=kenar)
    ax.text(x0 + 1.9, -0.55, "22,4 L · 1 mol", ha="center", fontsize=11.5)
    ax.text(x0 + 1.9, -1.3, "kütle: " + kutle, ha="center", fontsize=11.5, color=kenar)
kaydet(fig, __file__)
