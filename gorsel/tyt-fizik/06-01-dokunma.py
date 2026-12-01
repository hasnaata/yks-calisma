import sys; sys.path.insert(0, "tools")
from cizim import *

def kure(ax, x, r, ad, yuk, renk, dolgu):
    ax.add_patch(patches.Circle((x, r + 1.0), r, facecolor=dolgu, edgecolor=renk, lw=2))
    ax.plot([x, x], [0, 1.0], color=SOLUK, lw=3)          # yalıtkan ayak
    ax.plot([x - 0.35, x + 0.35], [0, 0], color=SOLUK, lw=3)
    ax.text(x, r + 1.0, yuk, ha="center", va="center", fontsize=14, color=renk, fontweight="bold")
    ax.text(x, 2 * r + 1.15, ad, ha="center", va="bottom", fontsize=13, fontweight="bold")

fig, ax = sekil(6.2, 3.4)
ax.axis("off"); ax.set_aspect("equal")
r = 0.6
# önce: ayrı küreler
kure(ax, 0.8, r, "K (r)", "−6q", MAVI, MAVI_ACIK)
kure(ax, 3.0, 2 * r, "L (2r)", "+12q", KIRMIZI, KIRMIZI_ACIK)
ax.text(1.9, -0.55, "Dokunmadan önce", ha="center", fontsize=12, color=SOLUK)
ax.annotate("", xy=(5.4, 1.6), xytext=(4.5, 1.6), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8, mutation_scale=16))
# sonra: değip ayrılmış
kure(ax, 6.2, r, "K (r)", "+2q", KIRMIZI, KIRMIZI_ACIK)
kure(ax, 8.4, 2 * r, "L (2r)", "+4q", KIRMIZI, KIRMIZI_ACIK)
ax.text(7.3, -0.55, "Dokunup ayrıldıktan sonra", ha="center", fontsize=12, color=SOLUK)
ax.set_xlim(-0.2, 9.9); ax.set_ylim(-0.9, 4.1)
kaydet(fig, __file__)
