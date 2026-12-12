import sys; sys.path.insert(0, "tools")
from cizim import *

# Mesnevi ve gazelde kafiye düzeni: her mısra bir çizgi, sonunda kafiye harfi
fig, ax = sekil(6.0, 4.2)
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
renk = {"a": MAVI, "b": YESIL, "c": SARI, "d": KIRMIZI}
def sutun(x, baslik, alt, harfler):
    ax.text(x + 2.1, 9.5, baslik, ha="center", va="center", fontsize=14, fontweight="bold", color=YAZI)
    ax.text(x + 2.1, 8.8, alt, ha="center", va="center", fontsize=10.5, color=SOLUK)
    y = 7.9
    for i, (h1, h2) in enumerate(harfler):
        ax.add_patch(patches.FancyBboxPatch((x - 0.1, y - 1.25), 4.4, 1.5, boxstyle="round,pad=0.02,rounding_size=0.15",
                                            fc="#f7f6f2", ec=CIZGI, lw=0.8))
        for j, h in enumerate((h1, h2)):
            yy = y - j * 0.75 - 0.1
            ax.plot([x + 0.2, x + 3.1], [yy, yy], color=SOLUK, lw=2.4, solid_capstyle="round")
            ax.text(x + 3.6, yy, h, ha="center", va="center", fontsize=14, fontweight="bold", color=renk[h])
        y -= 1.85
sutun(0.3, "Mesnevi", "her beyit kendi içinde", [("a", "a"), ("b", "b"), ("c", "c"), ("d", "d")])
sutun(5.5, "Gazel", "ilk beyitle kafiyeli", [("a", "a"), ("b", "a"), ("c", "a"), ("d", "a")])
kaydet(fig, __file__)
