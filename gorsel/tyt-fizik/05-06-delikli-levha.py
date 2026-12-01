import sys; sys.path.insert(0, "tools")
from cizim import *

# Delikli kare levha: ilk hâl (gri kesikli) ve ısıtılmış hâl (kırmızı). Genleşme %15 abartılmıştır.
fig, ax = sekil(4.6, 3.6)
ax.axis("off"); ax.set_aspect("equal")
k = 1.15
for olcek, renk, stil, dolgu in [(k, KIRMIZI, "-", KIRMIZI_ACIK), (1, SOLUK, "--", "none")]:
    a = 2 * olcek; r = 0.55 * olcek
    ax.add_patch(patches.Rectangle((-a / 2, -a / 2), a, a, facecolor=dolgu, edgecolor=renk, lw=2, ls=stil))
    ax.add_patch(patches.Circle((0, 0), r, facecolor="white" if dolgu != "none" else "none", edgecolor=renk, lw=2, ls=stil))
ax.annotate("", xy=(0.55 * k, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=1.4))
ax.text(0.27, 0.12, "r", color=KIRMIZI, fontsize=13, ha="center")
ax.text(1.35, 0.6, "ısıtılınca", color=KIRMIZI, fontsize=11)
ax.text(1.35, 0.25, "ilk hâl", color=SOLUK, fontsize=11)
ax.text(0, -1.45, "Delik de levha gibi büyür.", ha="center", fontsize=11.5, color=YAZI)
ax.set_xlim(-1.4, 2.4); ax.set_ylim(-1.65, 1.3)
kaydet(fig, __file__)
