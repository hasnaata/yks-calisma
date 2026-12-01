import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: periyodik sistemin ilk dört periyodu; bazı elementler harflerle gösterilmiş (gerçek semboller değildir)
fig, ax = sekil(6.4, 2.6)
ax.set_xlim(-0.9, 18.1); ax.set_ylim(-4.2, 0.25); ax.set_aspect("equal"); ax.axis("off")
harfler = {(2, 1): "X", (3, 2): "Y", (3, 17): "Z", (2, 17): "T", (4, 1): "Q"}
for p in range(1, 5):
    sutunlar = [1, 18] if p == 1 else ([1, 2] + list(range(13, 19)) if p <= 3 else list(range(1, 19)))
    for s in sutunlar:
        A = s <= 2 or s >= 13
        harf = harfler.get((p, s))
        renk = MAVI_ACIK if harf else "white"
        ax.add_patch(patches.Rectangle((s - 1, -p), 0.94, 0.94, facecolor=renk, edgecolor=MAVI if A else SOLUK, lw=0.8))
        if harf:
            ax.text(s - 0.53, -p + 0.45, harf, ha="center", va="center", fontsize=11, fontweight="bold", color=MAVI)
    ax.text(-0.4, -p + 0.47, str(p), ha="center", va="center", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
