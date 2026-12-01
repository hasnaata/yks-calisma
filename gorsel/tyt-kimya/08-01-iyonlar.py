import sys; sys.path.insert(0, "tools")
from cizim import *

# Tanecik düzeyinde üç sulu çözelti: asit H3O+ verir, baz OH- verir, etil alkol iyon vermez.

def beher(ax, x0, tanecikler, ust, alt, renk):
    ax.add_patch(patches.Rectangle((x0 + 0.05, 0.05), 1.9, 2.0, color=MAVI_ACIK, zorder=1))
    ax.plot([x0, x0, x0 + 2.0, x0 + 2.0], [2.5, 0, 0, 2.5], color=SOLUK, lw=2.4, zorder=3)
    for (x, y, yazi, r) in tanecikler:
        ax.text(x0 + x, y, yazi, ha="center", va="center", fontsize=11, color="white" if r != "beyaz" else YAZI, zorder=5,
                bbox=dict(boxstyle="round,pad=0.25", fc=r if r != "beyaz" else "white", ec=SOLUK if r == "beyaz" else r, lw=1))
    ax.text(x0 + 1.0, -0.3, ust, ha="center", va="top", fontsize=13, fontweight="bold")
    ax.text(x0 + 1.0, -0.8, alt, ha="center", va="top", fontsize=12, color=renk, fontweight="bold")

H3O, CL = "H$_3$O$^+$", "Cl$^-$"
NA, OH = "Na$^+$", "OH$^-$"
ALK = "C$_2$H$_5$OH"
konum6 = [(0.5, 1.65), (1.5, 1.65), (0.5, 1.05), (1.5, 1.05), (0.5, 0.45), (1.5, 0.45)]

fig, ax = sekil(6.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
asit = [(x, y, H3O if i % 2 == 0 else CL, KIRMIZI if i % 2 == 0 else SOLUK) for i, (x, y) in enumerate([(0.5, 1.65), (1.5, 1.65), (1.5, 1.05), (0.5, 1.05), (0.5, 0.45), (1.5, 0.45)])]
baz = [(x, y, OH if i % 2 == 0 else NA, MAVI if i % 2 == 0 else SOLUK) for i, (x, y) in enumerate([(0.5, 1.65), (1.5, 1.65), (1.5, 1.05), (0.5, 1.05), (0.5, 0.45), (1.5, 0.45)])]
alk = [(1.0, 1.65, ALK, "beyaz"), (1.0, 1.05, ALK, "beyaz"), (1.0, 0.45, ALK, "beyaz")]
beher(ax, 0, asit, "HCl(suda)", "asit", KIRMIZI)
beher(ax, 2.5, baz, "NaOH(suda)", "baz", MAVI)
beher(ax, 5.0, alk, "C$_2$H$_5$OH(suda)", "iyon yok", SOLUK)
ax.set_xlim(-0.15, 7.15); ax.set_ylim(-1.3, 2.6)
kaydet(fig, __file__)
