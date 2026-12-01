import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 11: üç kapta tanecik görünümü: 1 HNO3(suda), 2 KOH(suda), 3 C6H12O6(suda). Kapların adı yazılmaz.

def beher(ax, x0, tanecikler, ad):
    ax.add_patch(patches.Rectangle((x0 + 0.05, 0.05), 1.9, 2.0, color=MAVI_ACIK, zorder=1))
    ax.plot([x0, x0, x0 + 2.0, x0 + 2.0], [2.5, 0, 0, 2.5], color=SOLUK, lw=2.4, zorder=3)
    for (x, y, yazi) in tanecikler:
        ax.text(x0 + x, y, yazi, ha="center", va="center", fontsize=11, color=YAZI, zorder=5,
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=SOLUK, lw=1))
    ax.text(x0 + 1.0, -0.3, ad, ha="center", va="top", fontsize=14, fontweight="bold")

yer = [(0.5, 1.65), (1.5, 1.65), (1.5, 1.05), (0.5, 1.05), (0.5, 0.45), (1.5, 0.45)]
k1 = [(x, y, "H$_3$O$^+$" if i % 2 == 0 else "NO$_3^-$") for i, (x, y) in enumerate(yer)]
k2 = [(x, y, "K$^+$" if i % 2 == 0 else "OH$^-$") for i, (x, y) in enumerate(yer)]
k3 = [(1.0, 1.65, "C$_6$H$_{12}$O$_6$"), (1.0, 1.05, "C$_6$H$_{12}$O$_6$"), (1.0, 0.45, "C$_6$H$_{12}$O$_6$")]

fig, ax = sekil(6.4, 3.1)
ax.set_aspect("equal"); ax.axis("off")
beher(ax, 0, k1, "1. kap"); beher(ax, 2.5, k2, "2. kap"); beher(ax, 5.0, k3, "3. kap")
ax.set_xlim(-0.15, 7.15); ax.set_ylim(-0.8, 2.6)
kaydet(fig, __file__)
