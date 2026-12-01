import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı miktar suda farklı miktarda şeker: I seyreltik, III derişik (karşılaştırmalı).
rng = np.random.default_rng(7)

def beher(ax, x0, n, ad, alt):
    ax.add_patch(patches.Rectangle((x0 + 0.05, 0.05), 1.7, 1.6, color=MAVI_ACIK, zorder=1))
    ax.plot([x0, x0, x0 + 1.8, x0 + 1.8], [2.2, 0, 0, 2.2], color=SOLUK, lw=2.4, zorder=3)
    noktalar = []
    while len(noktalar) < n:
        p = (x0 + 0.25 + rng.random() * 1.3, 0.25 + rng.random() * 1.2)
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.09 for q in noktalar):
            noktalar.append(p)
    for p in noktalar:
        ax.add_patch(patches.Circle(p, 0.09, color=MAVI, zorder=4))
    ax.text(x0 + 0.9, -0.3, ad, ha="center", va="top", fontsize=14, fontweight="bold")
    ax.text(x0 + 0.9, -0.75, alt, ha="center", va="top", fontsize=11.5, color=SOLUK)

fig, ax = sekil(6.2, 3.2)
ax.set_aspect("equal"); ax.axis("off")
beher(ax, 0, 3, "I", "en seyreltik")
beher(ax, 2.4, 7, "II", "arada")
beher(ax, 4.8, 13, "III", "en derişik")
ax.add_patch(patches.Circle((0.2, 2.6), 0.09, color=MAVI))
ax.text(0.4, 2.6, "= çözünmüş şeker taneciği (sular eşit)", va="center", fontsize=11.5, color=YAZI)
ax.set_xlim(-0.1, 6.7); ax.set_ylim(-1.2, 2.85)
kaydet(fig, __file__)
