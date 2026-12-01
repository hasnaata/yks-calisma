import sys; sys.path.insert(0, "tools")
from cizim import *

# Derişik asidin seyreltilmesi: asit suya eklenir (doğru), su asite eklenmez (yanlış).
# ciz(soru=True) alıştırma şekli içindir: doğru/yanlış ve sıçrama gösterilmez.

def panel(ax, x0, alttaki, dokulen, alt_renk, ust_renk, akis, baslik, baslik_renk, sicrama=False, isaret=None):
    # beher
    ax.add_patch(patches.Rectangle((x0 + 0.45, 0.33), 2.1, 1.4, color=alt_renk, zorder=1))
    ax.plot([x0 + 0.4, x0 + 0.4, x0 + 2.6, x0 + 2.6], [2.2, 0.3, 0.3, 2.2], color=SOLUK, lw=2.4, zorder=3)
    ax.text(x0 + 1.0, 0.95, alttaki, ha="center", va="center", fontsize=12.5, color=YAZI, zorder=4)
    # dökülen kap (eğik tüp)
    ax.add_patch(patches.Rectangle((x0 + 2.25, 2.85), 1.05, 0.38, angle=28, rotation_point=(x0 + 2.25, 2.85),
                                   facecolor=ust_renk, edgecolor=SOLUK, lw=2, zorder=3))
    ax.text(x0 + 2.95, 3.65, dokulen, ha="center", va="bottom", fontsize=12.5, color=YAZI)
    # baget ve akış
    ax.plot([x0 + 2.15, x0 + 1.75], [3.0, 0.45], color=SOLUK, lw=1.6, zorder=2)
    ax.plot([x0 + 2.25, x0 + 2.087, x0 + 1.951], [2.88, 2.6, 1.73], color=akis, lw=3, zorder=2.5)  # baget boyunca
    ax.text(x0 + 1.5, 4.55, baslik, ha="center", va="bottom", fontsize=13.5, fontweight="bold", color=baslik_renk)
    if sicrama:
        for (dx, dy) in [(1.2, 2.2), (0.9, 2.55), (1.45, 2.65), (0.7, 2.15), (1.15, 2.95)]:
            ax.add_patch(patches.Circle((x0 + dx, dy), 0.07, color=KIRMIZI, zorder=4))
        for dx in (0.85, 1.15, 1.45):
            ax.plot([x0 + dx, x0 + dx + 0.08, x0 + dx - 0.04, x0 + dx + 0.04], [1.85, 1.98, 2.08, 2.2], color=KIRMIZI, lw=1.4)
    if isaret == "dogru":
        ax.text(x0 + 0.45, 3.3, "✓", fontsize=30, color=YESIL, ha="center", va="center", fontweight="bold")
    if isaret == "yanlis":
        ax.text(x0 + 0.45, 3.3, "✗", fontsize=30, color=KIRMIZI, ha="center", va="center", fontweight="bold")

def ciz(soru=False):
    fig, ax = sekil(6.4, 3.6)
    ax.set_aspect("equal"); ax.axis("off")
    ASIT, SU = SARI_ACIK, MAVI_ACIK
    if soru:
        panel(ax, 0, "su", "derişik\nasit", SU, ASIT, SARI, "Düzenek 1", YAZI)
        panel(ax, 4.4, "derişik\nasit", "su", ASIT, SU, MAVI, "Düzenek 2", YAZI)
    else:
        panel(ax, 0, "su", "derişik\nasit", SU, ASIT, SARI, "Asit suya: doğru", YESIL, isaret="dogru")
        panel(ax, 4.4, "derişik\nasit", "su", ASIT, SU, MAVI, "Su asite: yanlış", KIRMIZI, sicrama=True, isaret="yanlis")
    ax.set_xlim(-0.1, 8.4); ax.set_ylim(0.1, 5.1)
    return fig

if __name__ == "__main__":
    kaydet(ciz(), __file__)
