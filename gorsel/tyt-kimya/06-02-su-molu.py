import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir H2O molekülünden 1 mol H2O'ya: formüldeki sayılar hem tanecik hem mol oranıdır
fig, ax = sekil(6.2, 3.6)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 12.9); ax.set_ylim(0, 7.2)

def su(x, y, r=0.62):
    ax.add_patch(patches.Circle((x, y), r, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.6, zorder=3))
    ax.text(x, y, "O", ha="center", va="center", fontsize=12, color=KIRMIZI, zorder=4, fontweight="bold")
    for dx in (-1, 1):
        hx, hy = x + dx * 0.78, y - 0.62
        ax.add_patch(patches.Circle((hx, hy), 0.36, fc=MAVI_ACIK, ec=MAVI, lw=1.4, zorder=2))
        ax.text(hx, hy, "H", ha="center", va="center", fontsize=10, color=MAVI, zorder=4)

su(1.6, 5.2)
ax.text(1.6, 3.55, "1 tane H$_2$O", ha="center", fontsize=12, fontweight="bold")
satir = ["2 tane H atomu", "1 tane O atomu", "kütle: 18 akb"]
for i, s in enumerate(satir):
    ax.text(1.6, 2.75 - 0.75 * i, s, ha="center", fontsize=11.5, color=YAZI)

ax.annotate("", xy=(6.0, 4.9), xytext=(3.6, 4.9), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.8, mutation_scale=18))
ax.text(4.8, 5.25, "$\\times\\ N_A$", ha="center", fontsize=13, color=SOLUK)

for (x, y) in [(7.2, 6.3), (9.2, 6.5), (11.2, 6.25), (8.2, 4.75), (10.2, 4.7), (12.0, 4.85)]:
    ax.add_patch(patches.Circle((x, y), 0.42, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=1.2, zorder=3))
    for dx in (-1, 1):
        ax.add_patch(patches.Circle((x + dx * 0.52, y - 0.42), 0.24, fc=MAVI_ACIK, ec=MAVI, lw=1.0, zorder=2))
ax.text(12.3, 6.4, "...", ha="center", fontsize=14, color=SOLUK)
ax.text(9.3, 3.55, "1 mol H$_2$O", ha="center", fontsize=12, fontweight="bold")
satir = ["$6{,}02\\cdot 10^{23}$ tane molekül", "2 mol H + 1 mol O atomu", "kütle: 18 g"]
for i, s in enumerate(satir):
    ax.text(9.3, 2.75 - 0.75 * i, s, ha="center", fontsize=11.5, color=YAZI)
kaydet(fig, __file__)
