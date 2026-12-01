import sys; sys.path.insert(0, "tools")
from cizim import *

# Üstte tek tür monomer (A), altta iki farklı monomer (A ve B) ile oluşan polimer
fig, ax = sekil(6.4, 3.8)
ax.set_xlim(0, 13); ax.set_ylim(-0.3, 7.6); ax.axis("off"); ax.set_aspect("equal")
r = 0.36

def boncuk(x, y, harf):
    fc, ec = (MAVI_ACIK, MAVI) if harf == "A" else (YESIL_ACIK, YESIL)
    ax.add_patch(patches.Circle((x, y), r, facecolor=fc, edgecolor=ec, lw=1.8, zorder=3))
    ax.text(x, y, harf, ha="center", va="center", fontsize=12, fontweight="bold", color=ec, zorder=4)

def satir(y, monomerler, zincir, baslik):
    ax.text(0.2, y + 1.15, baslik, fontsize=12, fontweight="bold")
    for i, h in enumerate(monomerler):
        boncuk(0.75 + 1.0 * i, y, h)
    ax.annotate("", xy=(3.65, y), xytext=(2.65, y), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2))
    xs = 4.4 + 0.95 * np.arange(len(zincir))
    ax.plot([xs[0] - 0.6, xs[-1] + 0.6], [y, y], color=SOLUK, lw=2, zorder=1)
    for x, h in zip(xs, zincir):
        boncuk(x, y, h)
    ax.text(xs[-1] + 0.75, y, "…", va="center", fontsize=14, color=SOLUK)

satir(5.0, ["A"], list("AAAAAAAA"), "Tek tür monomer:  –A–A–A–A–")
satir(1.4, ["A", "B"], list("ABABABAB"), "İki farklı monomer:  –A–B–A–B–")
ax.text(1.25, 0.3, "monomerler", ha="center", fontsize=11, color=SOLUK)
ax.text(7.7, 0.3, "polimer (zincir)", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
